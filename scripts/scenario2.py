
import os
import sys
import argparse
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, udf
from pyspark.sql.types import StringType
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.classification import LogisticRegression
from pyspark.ml.evaluation import BinaryClassificationEvaluator


def get_file_path(path, is_local, is_container=False):
    """
    Resolve file path for local vs container execution.
    - Local: use path as-is or with file:// prefix
    - Container: use /app/data prefix if path is relative
    """
    if is_container and not path.startswith(("/", "hdfs://", "file://")):
        # Inside container, map relative paths to /app/data
        return f"/app/data/{path}"
    elif path.startswith("file://"):
        # Remove file:// prefix for local execution
        return path[7:] if is_local else path
    return path


def main(input_path, output_dir=None, master=None, is_local=False, is_container=False):
    """Main execution function"""
    
    # 1) Start Spark
    builder = SparkSession.builder.appName("LogisticRegressionSimple")
    
    if master:
        builder = builder.master(master)
    elif not is_local:
        # Default to Spark master in container
        builder = builder.master("spark://spark-master:7077")
    
    spark = builder.getOrCreate()
    
    print("=" * 70)
    print("Scenario 2: Machine Learning with MLlib - Logistic Regression")
    print("=" * 70)
    print(f"Spark Master: {spark.conf.get('spark.master')}")
    print(f"Input file: {input_path}")
    print(f"Output directory: {output_dir}")
    print("=" * 70)
    
    # Resolve input path
    resolved_input = get_file_path(input_path, is_local, is_container)
    print(f"\n[Step 1] Reading CSV from: {resolved_input}")
    
    # 2) READ CSV
    if is_container and not resolved_input.startswith(("hdfs://", "file://")):
        # In container, use absolute path
        data = spark.read.csv(resolved_input, header=True, inferSchema=True)
    else:
        data = spark.read.csv(resolved_input, header=True, inferSchema=True)
    
    print("\n[Step 2] Data Schema:")
    data.printSchema()
    
    print("\n[Step 2] Sample data (first 10 rows):")
    data.show(10, truncate=False)
    
    # 3) SELECT - keep only columns we need
    print("\n[Step 3] Selecting columns: age, income, gender, label")
    data = data.select("age", "income", "gender", "label")
    
    # 4) FILTER - remove rows with nulls and enforce label 0 or 1
    print("\n[Step 4] Filtering: removing nulls and enforcing label in [0, 1]")
    data = data.filter(
        col("age").isNotNull() &
        col("income").isNotNull() &
        col("label").isNotNull()
    ).filter((col("label") == 0) | (col("label") == 1))
    
    print(f"Filtered data count: {data.count()}")
    
    # 5) GROUPBY example (optional): show average income by label
    print("\n[Step 5] Average income by label (example groupBy):")
    data.groupBy("label").avg("income").show()
    
    # 6) Feature assembly: assemble numeric features into vector
    #    if gender is numeric (0/1) it will be used directly; if it's string, cast will fail
    #    For a minimal script we assume gender is numeric (0/1). If it's string, index it first.
    print("\n[Step 6] Assembling features (age, income, gender) into feature vector...")
    assembler = VectorAssembler(inputCols=["age", "income", "gender"], outputCol="features")
    data_with_features = assembler.transform(data).select("features", "label")
    
    print("\n[Step 6] Data with features (first 5 rows):")
    data_with_features.show(5, truncate=False)
    
    # 7) Train/test split
    print("\n[Step 7] Splitting data into training (80%) and test (20%) sets...")
    train, test = data_with_features.randomSplit([0.8, 0.2], seed=42)
    train_count = train.count()
    test_count = test.count()
    print(f"Train count = {train_count}, Test count = {test_count}")
    
    # 8) Train logistic regression
    print("\n[Step 8] Training Logistic Regression model...")
    lr = LogisticRegression(featuresCol="features", labelCol="label", maxIter=50)
    model = lr.fit(train)
    print("✅ Model training completed!")
    
    # Print model summary
    print("\n[Step 8] Model Summary:")
    print(f"  Coefficients: {model.coefficients}")
    print(f"  Intercept: {model.intercept}")
    
    # 9) Predict on test
    print("\n[Step 9] Making predictions on test set...")
    predictions = model.transform(test).select("features", "label", "rawPrediction", "probability", "prediction")
    print("\nSample predictions (first 10 rows):")
    predictions.show(10, truncate=False)
    
    # Display all predictions in a readable format
    print("\n[Step 9] All Predictions Summary:")
    print("-" * 70)
    pred_rows = predictions.collect()
    for i, row in enumerate(pred_rows, 1):
        prob_array = row.probability.toArray()
        print(f"Prediction {i}:")
        print(f"  Actual Label: {int(row.label)} ({'Purchase' if row.label == 1 else 'No Purchase'})")
        print(f"  Predicted: {int(row.prediction)} ({'Purchase' if row.prediction == 1.0 else 'No Purchase'})")
        print(f"  Probability: [No Purchase: {prob_array[0]:.4f}, Purchase: {prob_array[1]:.4f}]")
        print(f"  {'✅ Correct' if row.label == row.prediction else 'Incorrect'}")
        print("-" * 70)
    
    # 10) Evaluate with AUC (areaUnderROC) and compute accuracy manually
    print("\n[Step 10] Evaluating model performance...")
    evaluator = BinaryClassificationEvaluator(
        labelCol="label", 
        rawPredictionCol="rawPrediction", 
        metricName="areaUnderROC"
    )
    auc = evaluator.evaluate(predictions)
    
    tp = predictions.filter((col("label") == 1.0) & (col("prediction") == 1.0)).count()
    tn = predictions.filter((col("label") == 0.0) & (col("prediction") == 0.0)).count()
    fp = predictions.filter((col("label") == 0.0) & (col("prediction") == 1.0)).count()
    fn = predictions.filter((col("label") == 1.0) & (col("prediction") == 0.0)).count()
    
    total = tp + tn + fp + fn
    accuracy = (tp + tn) / total if total > 0 else None
    
    # Calculate additional metrics
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0.0
    
    print("\n" + "=" * 70)
    print("EVALUATION RESULTS")
    print("=" * 70)
    print(f"AUC (Area Under ROC Curve) = {auc:.4f}")
    print(f"Accuracy = {accuracy:.4f} ({accuracy*100:.2f}%)" if accuracy else "Accuracy = None")
    print(f"Precision = {precision:.4f}")
    print(f"Recall = {recall:.4f}")
    print(f"F1 Score = {f1:.4f}")
    print(f"\nConfusion Matrix:")
    print(f"  True Positives (TP)  = {tp}")
    print(f"  True Negatives (TN)  = {tn}")
    print(f"  False Positives (FP) = {fp}")
    print(f"  False Negatives (FN) = {fn}")
    print("=" * 70)
    
    # Store evaluation results for saving
    eval_results = {
        "auc": auc,
        "accuracy": accuracy,
        "precision": precision,
        "recall": recall,
        "f1": f1,
        "tp": tp,
        "tn": tn,
        "fp": fp,
        "fn": fn,
        "train_count": train_count,
        "test_count": test_count
    }
    
    # 11) Save model and predictions (optional filenames)
    #    adjust paths if you run inside container (use file:/// or /opt/...)
    if output_dir:
        # Resolve output path
        if is_container and not output_dir.startswith(("/", "hdfs://", "file://")):
            resolved_output = f"/app/data/{output_dir}"
        elif output_dir.startswith("file://"):
            resolved_output = output_dir[7:] if is_local else output_dir
        else:
            resolved_output = output_dir
        
        # Create output directory if it doesn't exist
        if is_local or (is_container and not resolved_output.startswith("hdfs://")):
            os.makedirs(resolved_output, exist_ok=True)
        
        print(f"\n[Step 11] Saving outputs to: {resolved_output}")
        
        # Save model
        model_path = os.path.join(resolved_output, "logistic_regression_model")
        print(f"  Saving model to: {model_path}")
        model.write().overwrite().save(model_path)
        print("  ✅ Model saved!")
        
        # Save predictions as CSV (coalesce to single file for readability)
        # Convert probability vector to string for CSV export
        def probability_to_string(v):
            if v is None:
                return "None"
            return str(v.toArray().tolist())
        
        probability_udf = udf(probability_to_string, StringType())
        predictions_csv = predictions.select(
            "label",
            "prediction",
            probability_udf("probability").alias("probability")
        )
        
        csv_path = os.path.join(resolved_output, "predictions_csv")
        print(f"  Saving predictions (CSV) to: {csv_path}")
        predictions_csv.coalesce(1).write.mode("overwrite").option("header", "true").csv(csv_path)
        print("  ✅ Predictions (CSV) saved!")
        
        # Save predictions as Parquet
        parquet_path = os.path.join(resolved_output, "predictions_parquet")
        print(f"  Saving predictions (Parquet) to: {parquet_path}")
        predictions.write.mode("overwrite").parquet(parquet_path)
        print("  ✅ Predictions (Parquet) saved!")
        
        # Save evaluation summary to text file
        summary_path = os.path.join(resolved_output, "evaluation_summary.txt")
        print(f"  Saving evaluation summary to: {summary_path}")
        with open(summary_path, 'w') as f:
            f.write("=" * 70 + "\n")
            f.write("SCENARIO 2: LOGISTIC REGRESSION EVALUATION SUMMARY\n")
            f.write("=" * 70 + "\n\n")
            f.write(f"Dataset Information:\n")
            f.write(f"  Total records: {data.count()}\n")
            f.write(f"  Training set: {eval_results['train_count']} records\n")
            f.write(f"  Test set: {eval_results['test_count']} records\n\n")
            f.write(f"Model Information:\n")
            f.write(f"  Algorithm: Logistic Regression\n")
            f.write(f"  Features: age, income, gender\n")
            f.write(f"  Coefficients: {model.coefficients}\n")
            f.write(f"  Intercept: {model.intercept}\n\n")
            f.write(f"Evaluation Metrics:\n")
            f.write(f"  AUC (Area Under ROC Curve): {eval_results['auc']:.4f}\n")
            if eval_results['accuracy']:
                f.write(f"  Accuracy: {eval_results['accuracy']:.4f} ({eval_results['accuracy']*100:.2f}%)\n")
            f.write(f"  Precision: {eval_results['precision']:.4f}\n")
            f.write(f"  Recall: {eval_results['recall']:.4f}\n")
            f.write(f"  F1 Score: {eval_results['f1']:.4f}\n\n")
            f.write(f"Confusion Matrix:\n")
            f.write(f"  True Positives (TP):  {eval_results['tp']}\n")
            f.write(f"  True Negatives (TN):  {eval_results['tn']}\n")
            f.write(f"  False Positives (FP): {eval_results['fp']}\n")
            f.write(f"  False Negatives (FN): {eval_results['fn']}\n\n")
            f.write(f"Output Files:\n")
            f.write(f"  Model: {model_path}\n")
            f.write(f"  Predictions CSV: {csv_path}\n")
            f.write(f"  Predictions Parquet: {parquet_path}\n")
            f.write("=" * 70 + "\n")
        print("  ✅ Evaluation summary saved!")
        
        # Display saved file locations
        print("\n" + "=" * 70)
        print("OUTPUT FILES SAVED TO LOCAL PROJECT:")
        print("=" * 70)
        # Show the local path (relative to project root if in container)
        if is_container and resolved_output.startswith("/app/data/"):
            local_path = resolved_output.replace("/app/data/", "")
            print(f"  Local project path: {local_path}/")
        else:
            print(f"  Local project path: {resolved_output}/")
        print(f"  - Model: logistic_regression_model/")
        print(f"  - Predictions CSV: predictions_csv/")
        print(f"  - Predictions Parquet: predictions_parquet/")
        print(f"  - Summary: evaluation_summary.txt")
        print("=" * 70)
    
    # 12) Stop Spark
    print("\n[Final] Stopping Spark session...")
    spark.stop()
    print("✅ Scenario 2 completed successfully!")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Scenario 2: MLlib Logistic Regression for Customer Purchase Prediction"
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Path to customer_data.csv (relative or absolute)"
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory for model and predictions (optional)"
    )
    parser.add_argument(
        "--master",
        default=None,
        help="Spark master URL (e.g., spark://spark-master:7077). Auto-detected if not provided."
    )
    parser.add_argument(
        "--local",
        action="store_true",
        help="Run in local mode (default: auto-detect)"
    )
    parser.add_argument(
        "--container",
        action="store_true",
        help="Running inside container (adjusts file paths)"
    )
    
    args = parser.parse_args()
    
    # Auto-detect if running in container
    is_container = args.container or os.path.exists("/app/data")
    is_local = args.local or (not args.master and not is_container)
    
    main(
        input_path=args.input,
        output_dir=args.output,
        master=args.master,
        is_local=is_local,
        is_container=is_container
    )

