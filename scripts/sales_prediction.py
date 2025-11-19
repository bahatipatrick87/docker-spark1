import os
import sys
import argparse
from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    col, when, isnan, isnull, count, mean, stddev, 
    min as spark_min, max as spark_max, sum as spark_sum,
    avg, corr, round as spark_round
)
from pyspark.sql.types import StringType, DoubleType
from pyspark.ml.feature import VectorAssembler, StringIndexer, OneHotEncoder
from pyspark.ml.regression import LinearRegression
from pyspark.ml.evaluation import RegressionEvaluator
from pyspark.ml.stat import Correlation
from pyspark.ml.linalg import Vectors


def get_file_path(path, is_local, is_container=False):
    """Resolve file path for local vs container execution."""
    if is_container and not path.startswith(("/", "hdfs://", "file://")):
        return f"/app/data/{path}"
    elif path.startswith("file://"):
        return path[7:] if is_local else path
    return path


def create_spark_session(app_name="SalesPrediction", master=None, is_local=False):
    """Create SparkSession with appropriate configuration."""
    builder = SparkSession.builder.appName(app_name)
    
    if master:
        builder = builder.master(master)
    elif not is_local:
        builder = builder.master("spark://spark-master:7077")
    
    # Optimize for ML workloads
    builder = builder.config("spark.sql.adaptive.enabled", "true") \
                     .config("spark.sql.adaptive.coalescePartitions.enabled", "true")
    
    return builder.getOrCreate()


def explore_data(spark, data):
    """
    Perform exploratory data analysis with filter, groupby, and aggregation.
    This function demonstrates key Spark operations.
    """
    print("\n" + "=" * 80)
    print("EXPLORATORY DATA ANALYSIS (EDA)")
    print("=" * 80)
    
    # 1. Basic Overview
    print("\n[1] Dataset Overview:")
    total_records = data.count()
    total_features = len(data.columns)
    print(f"   Total records: {total_records}")
    print(f"   Total features: {total_features}")
    
    # 2. Schema
    print("\n[2] Schema:")
    data.printSchema()
    
    # 3. Sample Data
    print("\n[3] Sample Data (first 5 rows):")
    data.show(5, truncate=False)
    
    # 4. Statistical Summary
    print("\n[4] Statistical Summary (using describe()):")
    numeric_cols = [field.name for field in data.schema.fields 
                    if str(field.dataType) in ["IntegerType", "LongType", "FloatType", "DoubleType"]]
    if numeric_cols:
        data.select(numeric_cols).describe().show()
    
    # 5. FILTER Example - Filter high revenue customers
    print("\n[5] FILTER Example - Customers with revenue > $3000:")
    high_revenue = data.filter(col("predicted_revenue") > 3000)
    high_revenue_count = high_revenue.count()
    print(f"   Found {high_revenue_count} customers with revenue > $3000")
    high_revenue.select("customer_id", "age", "annual_income", "predicted_revenue").show(5)
    
    # 6. GROUPBY Example - Average revenue by product category
    print("\n[6] GROUPBY Example - Average revenue by product category:")
    revenue_by_category = data.groupBy("product_category").agg(
        avg("predicted_revenue").alias("avg_revenue"),
        count("customer_id").alias("customer_count"),
        spark_sum("predicted_revenue").alias("total_revenue")
    ).orderBy(col("avg_revenue").desc())
    revenue_by_category.show()
    
    # 7. GROUPBY Example - Average revenue by region
    print("\n[7] GROUPBY Example - Average revenue by region:")
    revenue_by_region = data.groupBy("region").agg(
        avg("predicted_revenue").alias("avg_revenue"),
        count("customer_id").alias("customer_count"),
        spark_min("predicted_revenue").alias("min_revenue"),
        spark_max("predicted_revenue").alias("max_revenue")
    ).orderBy(col("avg_revenue").desc())
    revenue_by_region.show()
    
    # 8. AGGREGATION Example - Overall statistics
    print("\n[8] AGGREGATION Example - Overall revenue statistics:")
    revenue_stats = data.agg(
        mean("predicted_revenue").alias("mean_revenue"),
        stddev("predicted_revenue").alias("stddev_revenue"),
        spark_min("predicted_revenue").alias("min_revenue"),
        spark_max("predicted_revenue").alias("max_revenue"),
        spark_sum("predicted_revenue").alias("total_revenue")
    )
    revenue_stats.show()
    
    # 9. FILTER + GROUPBY Example - High income customers by region
    print("\n[9] FILTER + GROUPBY Example - High income customers (>$50000) by region:")
    high_income_by_region = data.filter(col("annual_income") > 50000).groupBy("region").agg(
        avg("predicted_revenue").alias("avg_revenue"),
        count("customer_id").alias("customer_count")
    )
    high_income_by_region.show()
    
    # 10. Missing Values Check
    print("\n[10] Missing Values Check:")
    if numeric_cols:
        missing = data.select([count(when(isnan(c) | isnull(c), c)).alias(c) for c in numeric_cols])
        missing.show()
    
    return data


def perform_feature_selection(spark, data, target_col="predicted_revenue", correlation_threshold=0.05):
    """
    Perform feature selection using correlation analysis.
    Selects features that have correlation with target above threshold.
    
    Args:
        spark: SparkSession object
        data: Spark DataFrame
        target_col: Target variable column name
        correlation_threshold: Minimum correlation threshold (default: 0.1)
    
    Returns:
        selected_features: List of selected feature names
        correlation_results: DataFrame with correlation values
    """
    print("\n" + "=" * 80)
    print("FEATURE SELECTION - Correlation Analysis")
    print("=" * 80)
    
    # Get numeric columns (excluding target and customer_id)
    numeric_features = []
    for field in data.schema.fields:
        field_name = field.name
        dtype = str(field.dataType)
        # Check for numeric types (including variations like "DoubleType()" or "DoubleType")
        is_numeric = (
            "IntegerType" in dtype or 
            "LongType" in dtype or 
            "FloatType" in dtype or 
            "DoubleType" in dtype or
            dtype.startswith("Integer") or
            dtype.startswith("Long") or
            dtype.startswith("Float") or
            dtype.startswith("Double")
        )
        if is_numeric and field_name not in [target_col, "customer_id"]:
            numeric_features.append(field_name)
    
    # Debug: Print schema info if no numeric features found
    if not numeric_features:
        print(f"   ⚠️  WARNING: No numeric features found!")
        print(f"   Data schema fields:")
        for field in data.schema.fields:
            print(f"      - {field.name}: {field.dataType}")
        print(f"   Target column: {target_col}")
        print(f"   Excluded columns: {target_col}, customer_id")
    
    print(f"\n[1] Analyzing {len(numeric_features)} numeric features...")
    print(f"   Features: {', '.join(numeric_features)}")
    
    # Calculate correlations with target
    print("\n[2] Calculating correlations with target variable...")
    correlations = []
    
    for feature in numeric_features:
        try:
            corr_value = data.select(corr(feature, target_col)).collect()[0][0]
            if corr_value is not None:
                correlations.append({
                    "feature": feature,
                    "correlation": abs(corr_value),  # Use absolute value
                    "correlation_raw": corr_value
                })
        except Exception as e:
            print(f"   ⚠️  Could not calculate correlation for {feature}: {e}")
    
    # Create correlation DataFrame
    if correlations:
        from pyspark.sql import Row
        corr_rows = [Row(**corr_dict) for corr_dict in correlations]
        corr_df = spark.createDataFrame(corr_rows)
        corr_df = corr_df.orderBy(col("correlation").desc())
        
        print("\n[3] Feature Correlations with Target (sorted by absolute correlation):")
        corr_df.show(truncate=False)
        
        # Select features above threshold
        selected_features = corr_df.filter(col("correlation") >= correlation_threshold) \
                                   .select("feature").rdd.flatMap(lambda x: x).collect()
        
        print(f"\n[4] Selected Features (correlation >= {correlation_threshold}):")
        print(f"   Selected: {len(selected_features)} out of {len(numeric_features)} features")
        
        # Safety check: If too few features selected, use all features
        # This ensures we have enough features for a good model
        # Minimum 5 features recommended for good model performance
        min_features_required = 5
        
        if len(selected_features) < min_features_required:
            print(f"\n   ⚠️  Warning: Only {len(selected_features)} features selected (minimum {min_features_required} recommended).")
            print(f"   ⚠️  This may cause poor model performance (low R² score).")
            print(f"   ✅ Solution: Using all {len(numeric_features)} features for better model performance.")
            selected_features = numeric_features
            print(f"   ✅ Using all features: {', '.join(selected_features)}")
        else:
            print(f"   ✅ Selected {len(selected_features)} features: {', '.join(selected_features)}")
        
        # If no features selected at all, use all features
        if not selected_features:
            print(f"   ⚠️  No features above threshold. Using all {len(numeric_features)} features.")
            selected_features = numeric_features
    else:
        print("   ⚠️  Could not calculate correlations. Using all numeric features.")
        selected_features = numeric_features
    
    return selected_features, corr_df if correlations else None


def preprocess_data(data):
    """
    Preprocess and clean the data.
    Simple and easy to understand data cleaning steps.
    """
    print("\n" + "=" * 80)
    print("DATA PREPROCESSING")
    print("=" * 80)
    
    initial_count = data.count()
    print(f"\n[1] Initial record count: {initial_count}")
    
    # Cast numeric columns to double for consistency
    print("\n[2] Casting numeric columns to double...")
    numeric_cols_to_cast = [
        "age", "annual_income", "spending_score", "purchase_frequency",
        "avg_order_value", "membership_years", "promotion_usage",
        "website_visits", "last_purchase_days", "predicted_revenue"
    ]
    
    for col_name in numeric_cols_to_cast:
        if col_name in data.columns:
            data = data.withColumn(col_name, col(col_name).cast("double"))
    
    # Remove null values
    print("\n[3] Removing null values...")
    data = data.dropna()
    
    # Filter unrealistic values using FILTER
    print("\n[4] Filtering unrealistic values (using FILTER)...")
    data = data.filter(col("predicted_revenue") > 0) \
               .filter(col("age") > 0) \
               .filter(col("annual_income") > 0)
    
    final_count = data.count()
    print(f"\n[5] Final record count: {final_count}")
    print(f"   Removed: {initial_count - final_count} records")
    
    return data


def create_features(data, selected_numeric_features):
    """
    Create feature vectors for machine learning.
    Simplified feature engineering with clear steps.
    """
    print("\n" + "=" * 80)
    print("FEATURE ENGINEERING")
    print("=" * 80)
    
    # Step 1: Encode categorical variables
    print("\n[1] Encoding categorical variables...")
    categorical_cols = ["product_category", "region"]
    
    # String Indexing
    indexers = []
    for col_name in categorical_cols:
        indexer = StringIndexer(
            inputCol=col_name, 
            outputCol=f"{col_name}_indexed", 
            handleInvalid="keep"
        )
        indexers.append(indexer)
    
    # One-Hot Encoding
    encoders = []
    for col_name in categorical_cols:
        encoder = OneHotEncoder(
            inputCol=f"{col_name}_indexed", 
            outputCol=f"{col_name}_encoded"
        )
        encoders.append(encoder)
    
    # Apply encoding pipeline
    from pyspark.ml import Pipeline as MLPipeline
    encoding_pipeline = MLPipeline(stages=indexers + encoders)
    data = encoding_pipeline.fit(data).transform(data)
    print("   ✅ Categorical variables encoded")
    
    # Step 2: Assemble feature vector
    print("\n[2] Assembling feature vector...")
    
    # Use selected numeric features
    numeric_features = selected_numeric_features
    
    # Encoded categorical features
    encoded_features = [f"{col}_encoded" for col in categorical_cols]
    
    # All features to use
    all_features = numeric_features + encoded_features
    
    print(f"   Numeric features ({len(numeric_features)}): {', '.join(numeric_features)}")
    print(f"   Categorical features ({len(encoded_features)}): {', '.join(encoded_features)}")
    print(f"   Total features: {len(all_features)}")
    
    # Assemble features
    assembler = VectorAssembler(
        inputCols=all_features,
        outputCol="features",
        handleInvalid="skip"
    )
    
    data = assembler.transform(data)
    
    # Select final columns
    final_data = data.select("features", "predicted_revenue", "customer_id")
    
    print("   ✅ Feature vector assembled")
    
    return final_data, all_features


def train_model(train_data, test_data):
    """
    Train Linear Regression model.
    Simple and clear model training process.
    """
    print("\n" + "=" * 80)
    print("MODEL TRAINING - LINEAR REGRESSION")
    print("=" * 80)
    
    print("\n[1] Creating Linear Regression model...")
    print("   Algorithm: Linear Regression")
    print("   Target: Predicted Revenue")
    
    # Create model
    lr = LinearRegression(
        featuresCol="features",
        labelCol="predicted_revenue",
        maxIter=100,
        regParam=0.3,  # L2 regularization
        elasticNetParam=0.8,  # Mix of L1 and L2
        solver="normal"
    )
    
    print("\n[2] Model Hyperparameters:")
    print(f"   - Max iterations: {lr.getMaxIter()}")
    print(f"   - Regularization: {lr.getRegParam()}")
    print(f"   - Elastic Net: {lr.getElasticNetParam()}")
    print(f"   - Solver: {lr.getSolver()}")
    
    print("\n[3] Training model...")
    model = lr.fit(train_data)
    print("   ✅ Model training completed!")
    
    print("\n[4] Model Summary:")
    print(f"   - Number of coefficients: {len(model.coefficients)}")
    print(f"   - Intercept: {model.intercept:.2f}")
    print(f"   - Training iterations: {model.summary.totalIterations}")
    
    return model


def evaluate_model(model, test_data):
    """
    Evaluate the model performance.
    Simple evaluation with clear metrics.
    """
    print("\n" + "=" * 80)
    print("MODEL EVALUATION")
    print("=" * 80)
    
    # Make predictions
    print("\n[1] Making predictions on test set...")
    predictions = model.transform(test_data)
    
    # Show sample predictions
    print("\n[2] Sample Predictions (first 10):")
    predictions.select("customer_id", "predicted_revenue", "prediction").show(10, truncate=False)
    
    # Calculate metrics
    print("\n[3] Calculating evaluation metrics...")
    
    evaluator_rmse = RegressionEvaluator(
        labelCol="predicted_revenue",
        predictionCol="prediction",
        metricName="rmse"
    )
    
    evaluator_mae = RegressionEvaluator(
        labelCol="predicted_revenue",
        predictionCol="prediction",
        metricName="mae"
    )
    
    evaluator_r2 = RegressionEvaluator(
        labelCol="predicted_revenue",
        predictionCol="prediction",
        metricName="r2"
    )
    
    rmse = evaluator_rmse.evaluate(predictions)
    mae = evaluator_mae.evaluate(predictions)
    r2 = evaluator_r2.evaluate(predictions)
    
    # Additional metrics using aggregation
    from pyspark.sql.functions import abs as spark_abs
    predictions_with_error = predictions.withColumn(
        "error", spark_abs(col("predicted_revenue") - col("prediction"))
    ).withColumn(
        "percentage_error", 
        (spark_abs(col("predicted_revenue") - col("prediction")) / col("predicted_revenue")) * 100
    )
    
    # Use aggregation to calculate mean error
    error_stats = predictions_with_error.agg(
        mean("error").alias("mean_error"),
        mean("percentage_error").alias("mean_percentage_error")
    ).collect()[0]
    
    mean_error = error_stats["mean_error"]
    mean_percentage_error = error_stats["mean_percentage_error"]
    
    # Display results
    print("\n[4] Evaluation Results:")
    print("=" * 80)
    print(f"   RMSE (Root Mean Squared Error): {rmse:.2f}")
    print(f"   MAE (Mean Absolute Error):      {mae:.2f}")
    print(f"   R² (Coefficient of Determination): {r2:.4f}")
    print(f"   Mean Absolute Error:            {mean_error:.2f}")
    print(f"   Mean Percentage Error:          {mean_percentage_error:.2f}%")
    print("=" * 80)
    
    # Model interpretation
    print("\n[5] Model Interpretation:")
    if r2 > 0.7:
        print("   ✅ Excellent model fit (R² > 0.7)")
    elif r2 > 0.5:
        print("   ✅ Good model fit (R² > 0.5)")
    elif r2 > 0.3:
        print("   ⚠️  Moderate model fit (R² > 0.3)")
    else:
        print("   ⚠️  Poor model fit (R² < 0.3)")
    
    return predictions, {
        "rmse": rmse,
        "mae": mae,
        "r2": r2,
        "mean_error": mean_error,
        "mean_percentage_error": mean_percentage_error
    }


def save_results(model, predictions, metrics, output_dir, feature_names, all_predictions=None):
    """Save model and results to files."""
    print("\n" + "=" * 80)
    print("SAVING RESULTS")
    print("=" * 80)
    
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    # Save model
    model_path = os.path.join(output_dir, "linear_regression_model")
    print(f"\n[1] Saving model to: {model_path}")
    model.write().overwrite().save(model_path)
    print("   ✅ Model saved!")
    
    # Save test set predictions (CSV)
    test_csv_path = os.path.join(output_dir, "predictions_csv")
    print(f"\n[2] Saving test set predictions (CSV)...")
    predictions.select("customer_id", "predicted_revenue", "prediction") \
               .coalesce(1) \
               .write.mode("overwrite") \
               .option("header", "true") \
               .csv(test_csv_path)
    print(f"   ✅ Saved {predictions.count()} test set predictions")
    
    # Save test set predictions (Parquet)
    test_parquet_path = os.path.join(output_dir, "predictions_parquet")
    print(f"\n[3] Saving test set predictions (Parquet)...")
    predictions.write.mode("overwrite").parquet(test_parquet_path)
    print(f"   ✅ Saved {predictions.count()} test set predictions")
    
    # Save all predictions if provided
    if all_predictions is not None:
        all_csv_path = os.path.join(output_dir, "predictions_all_csv")
        print(f"\n[4] Saving all predictions (CSV)...")
        all_predictions.select("customer_id", "predicted_revenue", "prediction") \
                      .coalesce(1) \
                      .write.mode("overwrite") \
                      .option("header", "true") \
                      .csv(all_csv_path)
        all_count = all_predictions.count()
        print(f"   ✅ Saved {all_count} predictions")
        
        all_parquet_path = os.path.join(output_dir, "predictions_all_parquet")
        print(f"\n[5] Saving all predictions (Parquet)...")
        all_predictions.write.mode("overwrite").parquet(all_parquet_path)
        print(f"   ✅ Saved {all_count} predictions")
    
    # Save evaluation summary
    summary_path = os.path.join(output_dir, "evaluation_summary.txt")
    summary_num = "6" if all_predictions is not None else "4"
    print(f"\n[{summary_num}] Saving evaluation summary...")
    
    with open(summary_path, 'w') as f:
        f.write("=" * 80 + "\n")
        f.write("SALES PREDICTION - LINEAR REGRESSION MODEL EVALUATION SUMMARY\n")
        f.write("=" * 80 + "\n\n")
        
        f.write("MODEL INFORMATION:\n")
        f.write(f"  Algorithm: Linear Regression\n")
        f.write(f"  Features: {len(feature_names)}\n")
        
        # Separate numeric and categorical features
        numeric_features_list = [f for f in feature_names if not f.endswith('_encoded')]
        categorical_features_list = [f for f in feature_names if f.endswith('_encoded')]
        
        if numeric_features_list:
            f.write(f"  - Numeric features ({len(numeric_features_list)}): {', '.join(numeric_features_list)}\n")
        else:
            f.write(f"  - Numeric features: (none selected)\n")
        
        if categorical_features_list:
            f.write(f"  - Categorical features ({len(categorical_features_list)}): {', '.join([f.replace('_encoded', '') for f in categorical_features_list])}\n")
        else:
            f.write(f"  - Categorical features: product_category, region\n")
        
        f.write(f"  Intercept: {model.intercept:.4f}\n\n")
        
        f.write("EVALUATION METRICS:\n")
        f.write(f"  RMSE: {metrics['rmse']:.2f}\n")
        f.write(f"  MAE: {metrics['mae']:.2f}\n")
        f.write(f"  R²: {metrics['r2']:.4f}\n")
        f.write(f"  Mean Error: {metrics['mean_error']:.2f}\n")
        f.write(f"  Mean Percentage Error: {metrics['mean_percentage_error']:.2f}%\n\n")
        
        f.write("MODEL INTERPRETATION:\n")
        if metrics['r2'] > 0.7:
            f.write("  ✅ Excellent model fit (R² > 0.7)\n")
        elif metrics['r2'] > 0.5:
            f.write("  ✅ Good model fit (R² > 0.5)\n")
        else:
            f.write("  ⚠️  Moderate/Poor model fit\n")
        
        f.write("\nOUTPUT FILES:\n")
        f.write(f"  Model: {model_path}\n")
        f.write(f"  Test Predictions CSV: {test_csv_path}\n")
        f.write(f"  Test Predictions Parquet: {test_parquet_path}\n")
        if all_predictions is not None:
            f.write(f"  All Predictions CSV: {all_csv_path}\n")
            f.write(f"  All Predictions Parquet: {all_parquet_path}\n")
        f.write("=" * 80 + "\n")
    
    print("   ✅ Evaluation summary saved!")
    
    print("\n" + "=" * 80)
    print("OUTPUT FILES SAVED")
    print("=" * 80)
    print(f"  Output directory: {output_dir}/")
    print("=" * 80)


def main(input_path, output_dir=None, master=None, is_local=False, is_container=False):
    """
    Main execution function.
    Simple and clear workflow.
    """
    # Step 1: Create Spark session
    spark = create_spark_session("SalesPrediction", master, is_local)
    
    print("=" * 80)
    print("SALES PREDICTION USING LINEAR REGRESSION - PySpark MLlib")
    print("=" * 80)
    print(f"Spark Master: {spark.conf.get('spark.master')}")
    print(f"Input file: {input_path}")
    print(f"Output directory: {output_dir}")
    print("=" * 80)
    
    # Step 2: Load data
    resolved_input = get_file_path(input_path, is_local, is_container)
    print(f"\n[Step 1] Loading data from: {resolved_input}")
    data = spark.read.csv(resolved_input, header=True, inferSchema=True)
    
    # Step 3: Explore data (with filter, groupby, aggregation examples)
    data = explore_data(spark, data)
    
    # Step 4: Preprocess data
    data = preprocess_data(data)
    
    # Step 5: Feature selection
    # Note: Feature selection helps identify important features
    # We use a very low threshold (0.05) to ensure we get enough features
    # The safety check will use all features if too few are selected
    print("\n" + "=" * 80)
    print("FEATURE SELECTION")
    print("=" * 80)
    selected_features, correlation_df = perform_feature_selection(
        spark,
        data, 
        target_col="predicted_revenue", 
        correlation_threshold=0.05  # Low threshold to get most features
    )
    
    # Final validation: Ensure we have enough features for good model performance
    # If feature selection was too aggressive, the function will automatically use all features
    print(f"\n✅ Final feature selection: {len(selected_features)} features will be used in the model")
    
    # Step 6: Create features
    final_data, feature_names = create_features(data, selected_features)
    
    # Step 7: Split data
    print("\n" + "=" * 80)
    print("DATA SPLITTING")
    print("=" * 80)
    print("\nSplitting data: 80% training, 20% test...")
    train_data, test_data = final_data.randomSplit([0.8, 0.2], seed=42)
    train_count = train_data.count()
    test_count = test_data.count()
    print(f"Training set: {train_count} records")
    print(f"Test set: {test_count} records")
    
    # Step 8: Train model
    model = train_model(train_data, test_data)
    
    # Step 9: Evaluate model
    predictions, metrics = evaluate_model(model, test_data)
    
    # Step 10: Generate predictions for entire dataset
    print("\n" + "=" * 80)
    print("GENERATING PREDICTIONS FOR ENTIRE DATASET")
    print("=" * 80)
    print("Generating predictions for all records...")
    all_predictions = model.transform(final_data)
    all_count = all_predictions.count()
    print(f"✅ Generated predictions for {all_count} records")
    
    # Step 11: Save results
    if output_dir:
        resolved_output = get_file_path(output_dir, is_local, is_container)
        if is_local or (is_container and not resolved_output.startswith("hdfs://")):
            os.makedirs(resolved_output, exist_ok=True)
        save_results(model, predictions, metrics, resolved_output, feature_names, all_predictions)
    
    # Step 12: Stop Spark
    print("\n" + "=" * 80)
    print("COMPLETED")
    print("=" * 80)
    print("Stopping Spark session...")
    spark.stop()
    print("✅ Sales Prediction project completed successfully!")
    print("=" * 80)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Sales Prediction using Linear Regression - PySpark MLlib"
    )
    parser.add_argument("--input", required=True, help="Path to customer_sales_data.csv")
    parser.add_argument("--output", default=None, help="Output directory for model and predictions")
    parser.add_argument("--master", default=None, help="Spark master URL")
    parser.add_argument("--local", action="store_true", help="Run in local mode")
    parser.add_argument("--container", action="store_true", help="Running inside container")
    
    args = parser.parse_args()
    
    is_container = args.container or os.path.exists("/app/data")
    is_local = args.local or (not args.master and not is_container)
    
    main(
        input_path=args.input,
        output_dir=args.output,
        master=args.master,
        is_local=is_local,
        is_container=is_container
    )
