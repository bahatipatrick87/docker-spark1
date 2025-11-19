from pyspark.sql import SparkSession
from pyspark.sql.functions import col, avg, count, when, isnan, isnull
from pyspark.sql.types import DoubleType
from pyspark.ml.feature import VectorAssembler, StandardScaler
from pyspark.ml.regression import LinearRegression, RandomForestRegressor
from pyspark.ml.evaluation import RegressionEvaluator
import argparse
import os

def create_spark_session(app_name="HousingML", master=None, is_local=False):
    """Create optimized Spark session."""
    builder = SparkSession.builder.appName(app_name)
    
    if master:
        builder = builder.master(master)
    elif is_local:
        builder = builder.master("local[*]")
    else:
        builder = builder.master("spark://spark-master:7077")
    
    return builder \
        .config("spark.sql.shuffle.partitions", "10") \
        .config("spark.driver.memory", "1g") \
        .config("spark.executor.memory", "1g") \
        .config("spark.driver.maxResultSize", "512m") \
        .config("spark.sql.execution.arrow.pyspark.enabled", "false") \
        .getOrCreate()


def load_and_explore_data(spark, input_path):
    """Load and explore dataset."""
    print("\n" + "="*80)
    print("STEP 1: LOADING DATA")
    print("="*80)
    
    df = spark.read.csv(input_path, header=True, inferSchema=True)
    sample_df = df.sample(0.1, seed=42)
    
    print(f"Total records: ~{sample_df.count() * 10:,}")
    print(f"Total features: {len(df.columns)}")
    df.printSchema()
    df.select("id", "bedrooms", "bathrooms", "sqft_living", "price", "city").show(5)
    
    return df


def filter_and_aggregate(df):
    """Perform filtering and aggregation operations."""
    print("\n" + "="*80)
    print("STEP 2: FILTERING & AGGREGATION")
    print("="*80)
    
    df_sample = df.sample(0.2, seed=42)
    
    # Filter: Properties between $500K-$1M
    filtered = df_sample.filter((col("price") >= 500000) & (col("price") <= 1000000))
    print(f"\nProperties $500K-$1M: ~{filtered.count() / 0.2:,.0f}")
    filtered.select("bedrooms", "bathrooms", "price", "city").show(5)
    
    # Aggregate: Average price by city
    print("\nAverage price by city (Top 5):")
    df_sample.groupBy("city").agg(
        avg("price").alias("avg_price"),
        count("id").alias("count")
    ).orderBy(col("avg_price").desc()).limit(5).show()
    
    return df


def select_and_prepare_features(df):
    """Feature selection and engineering."""
    print("\n" + "="*80)
    print("STEP 3: FEATURE ENGINEERING")
    print("="*80)
    
    # Core features
    numeric_features = ["bedrooms", "bathrooms", "sqft_living", "sqft_lot", 
                       "floors", "waterfront", "view", "condition", "grade",
                       "sqft_above", "yr_built", "lat", "long"]
    
    # Sample and clean data
    df_sample = df.sample(0.4, seed=42)
    df_clean = df_sample.dropna(subset=numeric_features + ["price"])
    
    # Calculate correlations (top features only)
    print("\nCorrelation with price:")
    correlations = []
    for feat in numeric_features[:10]:
        try:
            corr = df_clean.stat.corr(feat, "price")
            correlations.append((feat, abs(corr)))
            print(f"  {feat:20s}: {corr:7.4f}")
        except:
            continue
    
    # Select top features
    correlations.sort(key=lambda x: x[1], reverse=True)
    selected_features = [f for f, _ in correlations[:8]]
    
    # Feature Engineering
    print("\nEngineered Features:")
    if "sqft_living" in df_clean.columns:
        df_clean = df_clean.withColumn("price_per_sqft", 
                                      col("price") / col("sqft_living"))
        selected_features.append("price_per_sqft")
        print("  ✓ price_per_sqft")
    
    if "bedrooms" in df_clean.columns and "bathrooms" in df_clean.columns:
        df_clean = df_clean.withColumn("total_rooms", 
                                      col("bedrooms") + col("bathrooms"))
        selected_features.append("total_rooms")
        print("  ✓ total_rooms")
    
    if "yr_built" in df_clean.columns:
        df_clean = df_clean.withColumn("property_age", 
                                      (2015 - col("yr_built")).cast(DoubleType()))
        selected_features.append("property_age")
        print("  ✓ property_age")
    
    # Cast to double and remove nulls
    for col_name in selected_features:
        df_clean = df_clean.withColumn(col_name, col(col_name).cast(DoubleType()))
    
    df_clean = df_clean.dropna(subset=selected_features + ["price"])
    
    # Limit dataset size to reduce memory usage
    final_count = df_clean.count()
    max_records = 10000  # Reduced for container memory constraints
    if final_count > max_records:
        df_clean = df_clean.sample(float(max_records) / final_count, seed=42)
        df_clean = df_clean.coalesce(2)  # Reduce partitions
    
    print(f"\nFinal features: {len(selected_features)}")
    print(f"Dataset size: {df_clean.count():,} records")
    
    return df_clean, selected_features


def train_linear_regression(df, feature_cols, output_dir=None):
    """Train Linear Regression model."""
    print("\n" + "="*80)
    print("STEP 4: LINEAR REGRESSION MODEL")
    print("="*80)
    
    # Assemble and scale features
    assembler = VectorAssembler(inputCols=feature_cols, outputCol="features", 
                                handleInvalid="skip")
    df_assembled = assembler.transform(df)
    
    scaler = StandardScaler(inputCol="features", outputCol="scaled_features",
                           withStd=True, withMean=True)
    scaler_model = scaler.fit(df_assembled)
    df_scaled = scaler_model.transform(df_assembled)
    
    # Prepare data
    df_model = df_scaled.select("scaled_features", col("price").alias("label"))
    df_model = df_model.coalesce(2)  # Reduce partitions for memory efficiency
    train_df, test_df = df_model.randomSplit([0.8, 0.2], seed=42)
    
    print(f"Training set: {train_df.count():,} | Test set: {test_df.count():,}")
    
    # Train model
    lr = LinearRegression(featuresCol="scaled_features", labelCol="label",
                         maxIter=10, regParam=0.1, elasticNetParam=0.5)
    lr_model = lr.fit(train_df)
    
    # Evaluate
    train_pred = lr_model.transform(train_df)
    test_pred = lr_model.transform(test_df)
    
    evaluator = RegressionEvaluator(labelCol="label", predictionCol="prediction")
    
    metrics = {
        "train_rmse": evaluator.evaluate(train_pred, {evaluator.metricName: "rmse"}),
        "test_rmse": evaluator.evaluate(test_pred, {evaluator.metricName: "rmse"}),
        "train_r2": evaluator.evaluate(train_pred, {evaluator.metricName: "r2"}),
        "test_r2": evaluator.evaluate(test_pred, {evaluator.metricName: "r2"}),
        "train_mae": evaluator.evaluate(train_pred, {evaluator.metricName: "mae"}),
        "test_mae": evaluator.evaluate(test_pred, {evaluator.metricName: "mae"})
    }
    
    print(f"\nResults:")
    print(f"  Test RMSE: ${metrics['test_rmse']:,.2f}")
    print(f"  Test R²:   {metrics['test_r2']:.4f}")
    print(f"  Test MAE:  ${metrics['test_mae']:,.2f}")
    
    # Save results
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        lr_model.write().overwrite().save(os.path.join(output_dir, "lr_model"))
        with open(os.path.join(output_dir, "lr_metrics.txt"), "w") as f:
            f.write(f"Test RMSE: ${metrics['test_rmse']:,.2f}\n")
            f.write(f"Test R²: {metrics['test_r2']:.4f}\n")
            f.write(f"Test MAE: ${metrics['test_mae']:,.2f}\n")
    
    return lr_model, metrics


def train_random_forest(df, feature_cols, output_dir=None):
    """Train Random Forest model."""
    print("\n" + "="*80)
    print("STEP 5: RANDOM FOREST MODEL")
    print("="*80)
    
    # Assemble features (no scaling needed for RF)
    assembler = VectorAssembler(inputCols=feature_cols, outputCol="features",
                                handleInvalid="skip")
    df_assembled = assembler.transform(df)
    
    # Prepare data
    df_model = df_assembled.select("features", col("price").alias("label"))
    df_model = df_model.coalesce(2)  # Reduce partitions for memory efficiency
    train_df, test_df = df_model.randomSplit([0.8, 0.2], seed=42)
    
    print(f"Training set: {train_df.count():,} | Test set: {test_df.count():,}")
    
    # Train model with reduced complexity for container memory constraints
    rf = RandomForestRegressor(featuresCol="features", labelCol="label",
                              numTrees=50, maxDepth=10, maxBins=32,
                              minInstancesPerNode=5, seed=42)
    rf_model = rf.fit(train_df)
    
    # Evaluate
    train_pred = rf_model.transform(train_df)
    test_pred = rf_model.transform(test_df)
    
    evaluator = RegressionEvaluator(labelCol="label", predictionCol="prediction")
    
    metrics = {
        "train_rmse": evaluator.evaluate(train_pred, {evaluator.metricName: "rmse"}),
        "test_rmse": evaluator.evaluate(test_pred, {evaluator.metricName: "rmse"}),
        "train_r2": evaluator.evaluate(train_pred, {evaluator.metricName: "r2"}),
        "test_r2": evaluator.evaluate(test_pred, {evaluator.metricName: "r2"}),
        "train_mae": evaluator.evaluate(train_pred, {evaluator.metricName: "mae"}),
        "test_mae": evaluator.evaluate(test_pred, {evaluator.metricName: "mae"})
    }
    
    print(f"\nResults:")
    print(f"  Test RMSE: ${metrics['test_rmse']:,.2f}")
    print(f"  Test R²:   {metrics['test_r2']:.4f}")
    print(f"  Test MAE:  ${metrics['test_mae']:,.2f}")
    
    # Feature importance
    print("\nTop 5 Features:")
    importances = list(zip(feature_cols, rf_model.featureImportances.toArray()))
    importances.sort(key=lambda x: x[1], reverse=True)
    for i, (feat, imp) in enumerate(importances[:5], 1):
        print(f"  {i}. {feat:20s}: {imp:.4f}")
    
    # Save results
    if output_dir:
        rf_model.write().overwrite().save(os.path.join(output_dir, "rf_model"))
        with open(os.path.join(output_dir, "rf_metrics.txt"), "w") as f:
            f.write(f"Test RMSE: ${metrics['test_rmse']:,.2f}\n")
            f.write(f"Test R²: {metrics['test_r2']:.4f}\n")
            f.write(f"Test MAE: ${metrics['test_mae']:,.2f}\n")
    
    return rf_model, metrics


def compare_models(lr_metrics, rf_metrics):
    """Compare both models."""
    print("\n" + "="*80)
    print("STEP 6: MODEL COMPARISON")
    print("="*80)
    
    print(f"\nLinear Regression:")
    print(f"  RMSE: ${lr_metrics['test_rmse']:,.2f}")
    print(f"  R²:   {lr_metrics['test_r2']:.4f}")
    
    print(f"\nRandom Forest:")
    print(f"  RMSE: ${rf_metrics['test_rmse']:,.2f}")
    print(f"  R²:   {rf_metrics['test_r2']:.4f}")
    
    winner = "Random Forest" if rf_metrics['test_rmse'] < lr_metrics['test_rmse'] else "Linear Regression"
    improvement = abs(lr_metrics['test_rmse'] - rf_metrics['test_rmse']) / lr_metrics['test_rmse'] * 100
    
    print(f"\n🏆 Winner: {winner}")
    print(f"   Improvement: {improvement:.2f}%")


def main():
    parser = argparse.ArgumentParser(description="Housing Price Prediction")
    parser.add_argument("--input", required=True, help="Input CSV file")
    parser.add_argument("--output", default=None, help="Output directory")
    parser.add_argument("--master", default=None, help="Spark master URL")
    parser.add_argument("--local", action="store_true", help="Local mode")
    args = parser.parse_args()
    
    # Create Spark session
    spark = create_spark_session(master=args.master, is_local=args.local)
    
    try:
        # Pipeline
        df = load_and_explore_data(spark, args.input)
        df = filter_and_aggregate(df)
        df_prepared, features = select_and_prepare_features(df)
        lr_model, lr_metrics = train_linear_regression(df_prepared, features, args.output)
        rf_model, rf_metrics = train_random_forest(df_prepared, features, args.output)
        compare_models(lr_metrics, rf_metrics)
        
        print("\n" + "="*80)
        print(" PROCESS COMPLETED SUCCESSFULLY")
        print("="*80)
        
    finally:
        spark.stop()


if __name__ == "__main__":
    main()

    