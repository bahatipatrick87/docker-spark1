"""
Housing Price Prediction using Spark MLlib - OPTIMIZED VERSION
==============================================================
This script is optimized for memory efficiency and reliability.
- Uses sampling to reduce memory usage
- Saves outputs incrementally
- Handles errors gracefully
"""

import os
import sys
import argparse
from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col, count, mean, stddev, 
    min as spark_min, max as spark_max, sum as spark_sum,
    avg, round as spark_round
)
from pyspark.sql.types import DoubleType, IntegerType
from pyspark.ml.feature import VectorAssembler, StringIndexer, StandardScaler
from pyspark.ml.regression import LinearRegression
from pyspark.ml.evaluation import RegressionEvaluator


def get_file_path(path, is_local, is_container=False):
    """Resolve file path for local vs container execution."""
    if is_container and not path.startswith(("/", "hdfs://", "file://")):
        return f"/app/data/{path}"
    elif path.startswith("file://"):
        return path[7:] if is_local else path
    return path


def create_spark_session(app_name="HousingPricePrediction", master=None, is_local=False):
    """Create SparkSession with memory-optimized configuration."""
    builder = SparkSession.builder.appName(app_name)
    
    if master:
        builder = builder.master(master)
    elif is_local:
        builder = builder.master("local[*]")
    else:
        builder = builder.master("spark://spark-master:7077")
    
    # Memory-optimized configuration
    builder = builder \
        .config("spark.sql.adaptive.enabled", "true") \
        .config("spark.sql.adaptive.coalescePartitions.enabled", "true") \
        .config("spark.sql.shuffle.partitions", "30") \
        .config("spark.sql.execution.arrow.pyspark.enabled", "false") \
        .config("spark.sql.adaptive.skewJoin.enabled", "false") \
        .config("spark.memory.fraction", "0.5") \
        .config("spark.memory.storageFraction", "0.2") \
        .config("spark.sql.broadcastTimeout", "600")
    
    # Memory settings - use less memory to avoid OOM
    if is_local:
        builder = builder \
            .config("spark.driver.memory", "1g") \
            .config("spark.executor.memory", "1g")
    else:
        builder = builder \
            .config("spark.driver.memory", "512m") \
            .config("spark.executor.memory", "512m") \
            .config("spark.driver.maxResultSize", "256m")
    
    return builder.getOrCreate()


def save_status(output_dir, message):
    """Save status message to file."""
    if output_dir:
        try:
            status_file = os.path.join(output_dir, "status.txt")
            with open(status_file, "a") as f:
                f.write(f"{message}\n")
        except:
            pass


def load_and_explore_data(spark, input_path, output_dir=None):
    """Load the housing dataset and perform initial exploration."""
    print("\n" + "=" * 80)
    print("LOADING AND EXPLORING DATA")
    print("=" * 80)
    
    try:
        save_status(output_dir, "Status: Loading data...")
        
        # Load data
        print(f"\n[1] Loading data from: {input_path}")
        df = spark.read.csv(input_path, header=True, inferSchema=True)
        
        # Basic info - use sampling for count to save memory
        print("   Counting records (using sample)...")
        sample_df = df.sample(0.1, seed=42)
        sample_count = sample_df.count()
        total_records = sample_count * 10  # Approximate
        total_features = len(df.columns)
        print(f"   Total records: ~{total_records:,}")
        print(f"   Total features: {total_features}")
        
        save_status(output_dir, f"Status: Data loaded - ~{total_records:,} records")
        
        # Schema
        print("\n[2] Schema:")
        df.printSchema()
        
        # Sample data
        print("\n[3] Sample Data (first 5 rows):")
        df.select("id", "bedrooms", "bathrooms", "sqft_living", "price", "city").show(5, truncate=False)
        
        # Statistical summary - use simple aggregations
        print("\n[4] Statistical Summary (key columns):")
        summary_cols = ["price", "bedrooms", "bathrooms", "sqft_living"]
        available_cols = [c for c in summary_cols if c in df.columns]
        if available_cols:
            # Use sampling for stats
            stats_df = df.sample(0.2, seed=42).select(available_cols)
            stats = stats_df.agg(
                *[mean(c).alias(f"avg_{c}") for c in available_cols],
                *[spark_min(c).alias(f"min_{c}") for c in available_cols],
                *[spark_max(c).alias(f"max_{c}") for c in available_cols]
            ).collect()[0]
            
            print("   Column Statistics:")
            for col_name in available_cols:
                print(f"   {col_name:15s}: avg={stats[f'avg_{col_name}']:.2f}, min={stats[f'min_{col_name}']:.2f}, max={stats[f'max_{col_name}']:.2f}")
        
        save_status(output_dir, "Status: Data exploration completed")
        return df
    except Exception as e:
        print(f"ERROR loading data: {str(e)}")
        save_status(output_dir, f"Status: ERROR - {str(e)}")
        raise


def filter_data(df, output_dir=None):
    """FILTER OPERATIONS - Simplified to save memory."""
    print("\n" + "=" * 80)
    print("FILTER OPERATIONS")
    print("=" * 80)
    
    try:
        save_status(output_dir, "Status: Starting filter operations...")
        
        # Use sampling for all filters to save memory
        sample_ratio = 0.2
        df_sample = df.sample(sample_ratio, seed=42)
        
        # Filter 1: Properties with price between $500,000 and $1,000,000
        print("\n[1] Filter: Properties with price between $500,000 and $1,000,000")
        filtered_price = df_sample.filter((col("price") >= 500000) & (col("price") <= 1000000))
        count_price = filtered_price.count() / sample_ratio  # Approximate
        print(f"   Approximate Count: {count_price:,.0f}")
        filtered_price.select("id", "bedrooms", "bathrooms", "sqft_living", "price", "city").show(5)
        
        # Filter 2: Properties built after 2000
        print("\n[2] Filter: Properties built after 2000")
        filtered_year = df_sample.filter(col("yr_built") > 2000)
        count_year = filtered_year.count() / sample_ratio
        print(f"   Approximate Count: {count_year:,.0f}")
        if count_year > 0:
            filtered_year.select("id", "yr_built", "price", "city").show(5)
        
        # Filter 3: Properties with waterfront
        print("\n[3] Filter: Properties with waterfront")
        filtered_waterfront = df_sample.filter(col("waterfront") == 1)
        count_waterfront = filtered_waterfront.count() / sample_ratio
        print(f"   Approximate Count: {count_waterfront:,.0f}")
        if count_waterfront > 0:
            filtered_waterfront.select("id", "waterfront", "price", "city").show(5)
        
        # Filter 4: Properties with 3+ bedrooms
        print("\n[4] Filter: Properties with 3+ bedrooms")
        filtered_bedrooms = df_sample.filter(col("bedrooms") >= 3)
        count_bedrooms = filtered_bedrooms.count() / sample_ratio
        print(f"   Approximate Count: {count_bedrooms:,.0f}")
        if count_bedrooms > 0:
            filtered_bedrooms.select("id", "bedrooms", "bathrooms", "price").show(5)
        
        # Filter 5: Properties in specific cities
        print("\n[5] Filter: Properties in Seattle, Bellevue, or Redmond")
        filtered_cities = df_sample.filter(col("city").isin(["Seattle", "Bellevue", "Redmond"]))
        city_stats = filtered_cities.groupBy("city").agg(
            count("id").alias("count"),
            avg("price").alias("avg_price")
        )
        city_stats.show()
        
        save_status(output_dir, "Status: Filter operations completed")
        return filtered_price
    except Exception as e:
        print(f"ERROR in filter operations: {str(e)}")
        save_status(output_dir, f"Status: Filter ERROR - {str(e)}")
        return df.filter(col("price").isNotNull())


def groupby_aggregation(df, output_dir=None):
    """GROUPBY AND AGGREGATION OPERATIONS - Simplified to save memory."""
    print("\n" + "=" * 80)
    print("GROUPBY AND AGGREGATION OPERATIONS")
    print("=" * 80)
    
    try:
        save_status(output_dir, "Status: Starting aggregation operations...")
        
        # Use sampling to reduce memory usage
        sample_ratio = 0.2
        df_sample = df.sample(sample_ratio, seed=42)
        
        # Aggregation 1: Average price by city (top 5)
        print("\n[1] Average price by city (top 5):")
        avg_price_by_city = df_sample.groupBy("city").agg(
            avg("price").alias("avg_price"),
            count("id").alias("property_count")
        ).orderBy(col("avg_price").desc()).limit(5)
        avg_price_by_city.show(truncate=False)
        
        # Aggregation 2: Statistics by number of bedrooms
        print("\n[2] Statistics by number of bedrooms:")
        stats_by_bedrooms = df_sample.groupBy("bedrooms").agg(
            count("id").alias("property_count"),
            avg("price").alias("avg_price")
        ).orderBy("bedrooms").limit(8)
        stats_by_bedrooms.show()
        
        # Aggregation 3: Average price by condition
        print("\n[3] Average price by condition:")
        stats_by_condition = df_sample.groupBy("condition").agg(
            count("id").alias("property_count"),
            avg("price").alias("avg_price")
        ).orderBy("condition").limit(5)
        stats_by_condition.show()
        
        save_status(output_dir, "Status: Aggregation operations completed")
        return avg_price_by_city
    except Exception as e:
        print(f"ERROR in aggregation operations: {str(e)}")
        save_status(output_dir, f"Status: Aggregation ERROR - {str(e)}")
        return df.select("city", "price").limit(5)


def feature_selection(df, output_dir=None):
    """FEATURE SELECTION - Optimized for memory."""
    print("\n" + "=" * 80)
    print("FEATURE SELECTION")
    print("=" * 80)
    
    try:
        save_status(output_dir, "Status: Starting feature selection...")
        
        # Select numeric features
        numeric_features = [
            "bedrooms", "bathrooms", "sqft_living", "sqft_lot", "floors",
            "waterfront", "view", "condition", "grade",
            "sqft_above", "sqft_basement", "yr_built",
            "lat", "long", "sqft_living15"
        ]
        
        available_features = [f for f in numeric_features if f in df.columns]
        
        # Use sampling for correlation calculation
        print("\n[1] Preparing numeric features for correlation analysis...")
        sample_ratio = 0.15  # Use 15% of data for correlation
        df_sample = df.sample(sample_ratio, seed=42)
        numeric_df = df_sample.select([col(c).cast(DoubleType()).alias(c) for c in available_features] + [col("price").cast(DoubleType()).alias("price")])
        numeric_df = numeric_df.dropna()
        count_clean = numeric_df.count()
        print(f"   Cleaned dataset size: {count_clean:,} records (sampled)")
        
        save_status(output_dir, f"Status: Correlation analysis - {count_clean:,} records")
        
        # Calculate correlations - limit to top 10 features
        print("\n[2] Correlation Analysis with Target Variable (price):")
        correlations = []
        features_to_check = available_features[:10]  # Check only 10 features
        
        for feature in features_to_check:
            try:
                corr_value = numeric_df.stat.corr(feature, "price")
                if corr_value is not None:
                    abs_corr = abs(corr_value)
                    correlations.append((feature, corr_value, abs_corr))
                    print(f"   {feature:20s} -> price: {corr_value:7.4f}")
            except Exception as e:
                print(f"   Warning: Could not calculate correlation for {feature}: {str(e)}")
                continue
        
        if not correlations:
            print("   WARNING: No correlations calculated. Using default features.")
            selected_features = ["bedrooms", "bathrooms", "sqft_living", "grade", "condition"]
            save_status(output_dir, f"Status: Using default features - {len(selected_features)} features")
            return selected_features, selected_features[:5]
        
        # Sort by absolute correlation
        correlations.sort(key=lambda x: x[2], reverse=True)
        
        print("\n[3] Top features by absolute correlation with price:")
        top_features = [feat for feat, _, _ in correlations[:8]]
        for i, (feat, corr_val, abs_corr) in enumerate(correlations[:8], 1):
            print(f"   {i:2d}. {feat:20s}: {corr_val:7.4f} (abs: {abs_corr:.4f})")
        
        # Feature selection based on correlation threshold
        correlation_threshold = 0.05  # Lower threshold
        selected_features = [feat for feat, _, abs_corr in correlations if abs_corr >= correlation_threshold]
        
        # Ensure we have at least 5 features
        if len(selected_features) < 5:
            selected_features = [feat for feat, _, _ in correlations[:8]]
        
        print(f"\n[4] Selected features: {len(selected_features)} features")
        print(f"   Features: {', '.join(selected_features)}")
        
        save_status(output_dir, f"Status: Feature selection completed - {len(selected_features)} features")
        return selected_features, top_features
    except Exception as e:
        print(f"ERROR in feature selection: {str(e)}")
        save_status(output_dir, f"Status: Feature selection ERROR - {str(e)}")
        default_features = ["bedrooms", "bathrooms", "sqft_living", "grade", "condition"]
        available_default = [f for f in default_features if f in df.columns]
        return available_default, available_default[:5]


def prepare_features(df, selected_features, output_dir=None):
    """Prepare features for ML model."""
    print("\n" + "=" * 80)
    print("FEATURE PREPARATION")
    print("=" * 80)
    
    try:
        save_status(output_dir, "Status: Starting feature preparation...")
        
        # Remove rows with null values
        print("\n[1] Cleaning data...")
        required_cols = [c for c in selected_features + ["price"] if c in df.columns]
        df_clean = df.dropna(subset=required_cols)
        
        # Select numeric features
        feature_cols = [c for c in selected_features if c in df_clean.columns]
        
        # Handle categorical features (skip to save memory)
        # Just use numeric features for now
        
        # Ensure all feature columns are numeric
        for col_name in feature_cols:
            try:
                df_clean = df_clean.withColumn(col_name, col(col_name).cast(DoubleType()))
            except Exception as e:
                print(f"   Warning: Could not cast {col_name}: {str(e)}")
                if col_name in feature_cols:
                    feature_cols.remove(col_name)
        
        # Remove any remaining null values
        df_clean = df_clean.dropna(subset=feature_cols + ["price"])
        
        print(f"\n[2] Selected features: {len(feature_cols)} features")
        print(f"   Features: {', '.join(feature_cols)}")
        
        # Use sampling if dataset is too large
        total_count = df_clean.count()
        print(f"\n[3] Cleaned dataset size: {total_count:,} records")
        
        # Limit dataset size to avoid memory issues
        max_records = 30000
        if total_count > max_records:
            print(f"   Dataset is large, using sample of {max_records:,} records...")
            sample_ratio = max_records / total_count
            df_clean = df_clean.sample(sample_ratio, seed=42)
            actual_count = df_clean.count()
            print(f"   Using {actual_count:,} records for training")
        else:
            actual_count = total_count
        
        if actual_count == 0:
            raise ValueError("No valid records after cleaning!")
        
        save_status(output_dir, f"Status: Feature preparation completed - {actual_count:,} records")
        return df_clean, feature_cols
    except Exception as e:
        print(f"ERROR in feature preparation: {str(e)}")
        save_status(output_dir, f"Status: Feature preparation ERROR - {str(e)}")
        raise


def train_linear_regression(df, feature_cols, output_dir=None):
    """Train Linear Regression model - Memory optimized."""
    print("\n" + "=" * 80)
    print("TRAINING LINEAR REGRESSION MODEL")
    print("=" * 80)
    
    try:
        save_status(output_dir, "Status: Starting model training...")
        
        # Assemble features
        print("\n[1] Assembling features...")
        assembler = VectorAssembler(
            inputCols=feature_cols,
            outputCol="features",
            handleInvalid="skip"
        )
        
        df_assembled = assembler.transform(df)
        save_status(output_dir, "Status: Features assembled")
        
        # Standardize features
        print("[2] Standardizing features...")
        scaler = StandardScaler(
            inputCol="features",
            outputCol="scaled_features",
            withStd=True,
            withMean=True
        )
        
        scaler_model = scaler.fit(df_assembled)
        df_scaled = scaler_model.transform(df_assembled)
        save_status(output_dir, "Status: Features standardized")
        
        # Select features and label
        df_model = df_scaled.select("scaled_features", col("price").alias("label"))
        
        # Split data - use smaller test set
        print("[3] Splitting data into train/test sets...")
        train_df, test_df = df_model.randomSplit([0.8, 0.2], seed=42)
        
        # Count training set
        train_count = train_df.count()
        
        # Limit test set size
        test_count_full = test_df.count()
        if test_count_full > 2000:
            test_df = test_df.sample(2000.0 / test_count_full, seed=42)
            test_count = test_df.count()
        else:
            test_count = test_count_full
        
        print(f"   Training set size: {train_count:,} records")
        print(f"   Test set size: {test_count:,} records")
        
        # Limit training set size if too large
        max_train_size = 15000
        if train_count > max_train_size:
            print(f"   Training set is large, using sample of {max_train_size:,} records...")
            sample_ratio = max_train_size / train_count
            train_df = train_df.sample(sample_ratio, seed=42)
            train_count = train_df.count()
            print(f"   Using {train_count:,} records for training")
        
        save_status(output_dir, f"Status: Data split - Train: {train_count:,}, Test: {test_count:,}")
        
        # Save progress
        if output_dir:
            try:
                progress_file = os.path.join(output_dir, "training_progress.txt")
                with open(progress_file, "w") as f:
                    f.write(f"Training set size: {train_count:,}\n")
                    f.write(f"Test set size: {test_count:,}\n")
            except:
                pass
        
        # Train model
        print("\n[4] Training Linear Regression model...")
        lr = LinearRegression(
            featuresCol="scaled_features",
            labelCol="label",
            maxIter=10,  # Reduced for memory
            regParam=0.1,
            elasticNetParam=0.5,
            solver="normal"
        )
        
        lr_model = lr.fit(train_df)
        print("   ✅ Model training completed!")
        
        save_status(output_dir, "Status: Model trained successfully")
        
        # Save model early
        if output_dir:
            try:
                model_path = os.path.join(output_dir, "model")
                print(f"   Saving model to: {model_path}")
                lr_model.write().overwrite().save(model_path)
                print("   ✅ Model saved!")
                save_status(output_dir, "Status: Model saved")
            except Exception as e:
                print(f"   Warning: Could not save model: {str(e)}")
        
        # Make predictions
        print("\n[5] Making predictions...")
        # Use smaller samples for evaluation
        train_sample = train_df.sample(0.2, seed=42) if train_count > 5000 else train_df
        train_predictions = lr_model.transform(train_sample)
        test_predictions = lr_model.transform(test_df)
        
        save_status(output_dir, "Status: Predictions made")
        
        # Evaluate model
        print("[6] Evaluating model...")
        evaluator_rmse = RegressionEvaluator(
            labelCol="label",
            predictionCol="prediction",
            metricName="rmse"
        )
        
        train_rmse = evaluator_rmse.evaluate(train_predictions)
        test_rmse = evaluator_rmse.evaluate(test_predictions)
        
        evaluator_r2 = RegressionEvaluator(
            labelCol="label",
            predictionCol="prediction",
            metricName="r2"
        )
        
        train_r2 = evaluator_r2.evaluate(train_predictions)
        test_r2 = evaluator_r2.evaluate(test_predictions)
        
        # Print results
        print("\n[7] Model Evaluation Results:")
        print(f"   Training RMSE: ${train_rmse:,.2f}")
        print(f"   Test RMSE: ${test_rmse:,.2f}")
        print(f"   Training R²: {train_r2:.4f}")
        print(f"   Test R²: {test_r2:.4f}")
        
        # Model summary
        print("\n[8] Model Summary:")
        print(f"   Coefficients: {len(lr_model.coefficients)}")
        print(f"   Intercept: {lr_model.intercept:.2f}")
        
        # Sample predictions
        print("\n[9] Sample Predictions (first 10):")
        test_predictions.select("label", "prediction").show(10)
        
        # Feature importance
        print("\n[10] Feature Importance (Top 10):")
        feature_importance = []
        try:
            coefficients = lr_model.coefficients.toArray()
            feature_importance = list(zip(feature_cols, coefficients))
            feature_importance.sort(key=lambda x: abs(x[1]), reverse=True)
            
            for i, (feat, coef) in enumerate(feature_importance[:10], 1):
                print(f"   {i:2d}. {feat:20s}: {coef:10.2f}")
        except Exception as e:
            print(f"   Warning: Could not extract feature importance: {str(e)}")
            feature_importance = [(feat, 0.0) for feat in feature_cols[:10]]
        
        # Save outputs
        if output_dir:
            print(f"\n[11] Saving outputs to: {output_dir}")
            try:
                # Save evaluation summary FIRST
                eval_summary_path = os.path.join(output_dir, "evaluation_summary.txt")
                print(f"   Saving evaluation summary...")
                with open(eval_summary_path, "w") as f:
                    f.write("Linear Regression Model Evaluation Summary\n")
                    f.write("=" * 50 + "\n\n")
                    f.write(f"Training RMSE: ${train_rmse:,.2f}\n")
                    f.write(f"Test RMSE: ${test_rmse:,.2f}\n")
                    f.write(f"Training R²: {train_r2:.4f}\n")
                    f.write(f"Test R²: {test_r2:.4f}\n\n")
                    f.write(f"Training set size: {train_count:,} records\n")
                    f.write(f"Test set size: {test_count:,} records\n\n")
                    if feature_importance:
                        f.write("Top 10 Features by Importance:\n")
                        for i, (feat, coef) in enumerate(feature_importance[:10], 1):
                            f.write(f"{i:2d}. {feat:20s}: {coef:10.2f}\n")
                print("   ✅ Evaluation summary saved!")
                save_status(output_dir, "Status: Evaluation summary saved")
                
                # Save predictions as CSV (limit to 500 rows)
                predictions_csv_path = os.path.join(output_dir, "predictions_csv")
                print(f"   Saving predictions (CSV)...")
                test_predictions_limited = test_predictions.select("label", "prediction").limit(500)
                test_predictions_limited.coalesce(1).write.mode("overwrite").option("header", "true").csv(predictions_csv_path)
                print("   ✅ Predictions (CSV) saved!")
                save_status(output_dir, "Status: Predictions CSV saved")
                
                # Save predictions as Parquet
                predictions_path = os.path.join(output_dir, "predictions")
                print(f"   Saving predictions (Parquet)...")
                test_predictions_limited.write.mode("overwrite").parquet(predictions_path)
                print("   ✅ Predictions (Parquet) saved!")
                save_status(output_dir, "Status: Predictions Parquet saved")
                
            except Exception as e:
                print(f"   WARNING: Could not save some outputs: {str(e)}")
                save_status(output_dir, f"Status: Output save WARNING - {str(e)}")
        
        return lr_model, test_predictions, {
            "train_rmse": train_rmse,
            "test_rmse": test_rmse,
            "train_r2": train_r2,
            "test_r2": test_r2
        }
    except Exception as e:
        print(f"ERROR in model training: {str(e)}")
        save_status(output_dir, f"Status: Model training ERROR - {str(e)}")
        import traceback
        traceback.print_exc()
        raise


def main():
    parser = argparse.ArgumentParser(description="Housing Price Prediction using Spark MLlib")
    parser.add_argument("--input", type=str, required=True, help="Input CSV file path")
    parser.add_argument("--output", type=str, default=None, help="Output directory for results")
    parser.add_argument("--master", type=str, default=None, help="Spark master URL")
    parser.add_argument("--local", action="store_true", help="Run in local mode")
    parser.add_argument("--container", action="store_true", help="Run in container mode")
    
    args = parser.parse_args()
    
    # Resolve input path
    input_path = get_file_path(args.input, args.local, args.container)
    output_dir = get_file_path(args.output, args.local, args.container) if args.output else None
    
    # Create output directory early
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        # Initialize status file
        status_file = os.path.join(output_dir, "status.txt")
        with open(status_file, "w") as f:
            f.write("Status: Starting\n")
    
    # Create Spark session
    spark = create_spark_session(
        app_name="HousingPricePrediction",
        master=args.master,
        is_local=args.local
    )
    
    try:
        # Load and explore data
        print("\n[Step 1/6] Loading and exploring data...")
        df = load_and_explore_data(spark, input_path, output_dir)
        
        # Filter operations
        print("\n[Step 2/6] Filtering data...")
        filtered_df = filter_data(df, output_dir)
        
        # GroupBy and aggregation operations
        print("\n[Step 3/6] Aggregating data...")
        aggregated_df = groupby_aggregation(df, output_dir)
        
        # Feature selection
        print("\n[Step 4/6] Selecting features...")
        selected_features, top_features = feature_selection(df, output_dir)
        
        # Prepare features
        print("\n[Step 5/6] Preparing features...")
        df_prepared, feature_cols = prepare_features(df, selected_features, output_dir)
        
        # Train model
        print("\n[Step 6/6] Training model...")
        model, predictions, metrics = train_linear_regression(df_prepared, feature_cols, output_dir)
        
        print("\n" + "=" * 80)
        print("PROCESS COMPLETED SUCCESSFULLY")
        print("=" * 80)
        print(f"\nFinal Metrics:")
        print(f"  Test RMSE: ${metrics['test_rmse']:,.2f}")
        print(f"  Test R²: {metrics['test_r2']:.4f}")
        
        if output_dir:
            save_status(output_dir, "Status: COMPLETED SUCCESSFULLY")
            print(f"\nResults saved to: {output_dir}")
            print(f"  - Model: {os.path.join(output_dir, 'model')}")
            print(f"  - Predictions (CSV): {os.path.join(output_dir, 'predictions_csv')}")
            print(f"  - Predictions (Parquet): {os.path.join(output_dir, 'predictions')}")
            print(f"  - Evaluation Summary: {os.path.join(output_dir, 'evaluation_summary.txt')}")
            print(f"  - Status: {os.path.join(output_dir, 'status.txt')}")
        
    except MemoryError as e:
        print(f"\nERROR: Out of memory! Process was killed.")
        save_status(output_dir, f"Status: FAILED - Out of memory")
        sys.exit(137)
    except Exception as e:
        print(f"\nERROR: Process failed with error: {str(e)}")
        save_status(output_dir, f"Status: FAILED - {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    finally:
        try:
            spark.stop()
            print("\nSpark session stopped.")
        except:
            pass


if __name__ == "__main__":
    main()

