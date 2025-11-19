#!/usr/bin/env python3
# scenario2_ml.py — simple, linear, easy to read

from pyspark.sql import SparkSession
from pyspark import SparkFiles
from pyspark.sql.functions import col, udf, concat_ws
import os
import argparse
from pyspark.sql.types import ArrayType, DoubleType
from pyspark.ml.feature import VectorAssembler, StandardScaler
from pyspark.ml.classification import LogisticRegression
from pyspark.ml.evaluation import BinaryClassificationEvaluator

# 1) start Spark
parser = argparse.ArgumentParser(description="Simple PySpark logistic regression demo")
parser.add_argument("--output-dir", dest="output_dir", default=None,
                help="Optional base directory to write outputs (models/predictions)."
                    " If not provided, when /opt is writable it will be used; otherwise"
                    " outputs are written relative to the current working directory.")
args = parser.parse_args()

spark = SparkSession.builder.appName("LogisticRegressionSimple").getOrCreate()

# 2) read CSV (script cwd or provide full path)
# Prefer local file in working directory, but when running inside containers we may
# copy the CSV to /opt/customer_data.csv. Check both locations and pick the
# first that exists so the script works both locally and in-container.
local_csv = "customer_data.csv"
container_csv = "/opt/customer_data.csv"
# If the file was shipped with spark-submit --files it will be available via SparkFiles
sparkfile_path = SparkFiles.get(local_csv) if SparkFiles.get(local_csv) else None
if sparkfile_path and os.path.exists(sparkfile_path):
    csv_path = sparkfile_path
elif os.path.exists(local_csv):
    csv_path = local_csv
elif os.path.exists(container_csv):
    csv_path = container_csv
else:
    # NOT using HDFS fallback: when running on a Spark cluster please either
    # 1) pass the CSV with spark-submit using --files /full/path/customer_data.csv
    #    so Spark distributes it to executors (then SparkFiles.get will resolve it),
    # or
    # 2) copy the same file to the same absolute path on every node (e.g. /opt/customer_data.csv)
    # If neither is true we exit with a helpful error instead of silently trying HDFS.
    import sys
    sys.stderr.write("ERROR: customer_data.csv not found.\n")
    sys.stderr.write("Put customer_data.csv next to the script for local runs,\n")
    sys.stderr.write("or run spark-submit with --files /opt/customer_data.csv so it is distributed to executors,\n")
    sys.stderr.write("or copy it to /opt/customer_data.csv on every Spark node.\n")
    sys.exit(2)

data = spark.read.csv(csv_path, header=True, inferSchema=True)
print("Loaded rows:")
data.show(truncate=False)

# 3) ensure right types
data = (data.withColumn("age", col("age").cast("double"))
            .withColumn("income", col("income").cast("double"))
            .withColumn("gender", col("gender").cast("double"))
            .withColumn("label", col("label").cast("double")))

# 4) assemble features and standard-scale them (good practice)
assembler = VectorAssembler(inputCols=["age", "income", "gender"], outputCol="raw_features")
df1 = assembler.transform(data)
scaler = StandardScaler(inputCol="raw_features", outputCol="features", withMean=True, withStd=True)
scaler_model = scaler.fit(df1)
df2 = scaler_model.transform(df1).select("features", "label")

print("Prepared dataset (features + label) sample:")
df2.show(truncate=False)

# 5) split
train, test = df2.randomSplit([0.8, 0.2], seed=42)
# if dataset tiny, ensure test has >=1 row
if test.count() == 0:
    train, test = df2.randomSplit([0.5, 0.5], seed=42)
print(f"Train count = {train.count()}, Test count = {test.count()}")

# 6) train logistic regression
lr = LogisticRegression(featuresCol="features", labelCol="label", maxIter=100)
model = lr.fit(train)

# 7) predict
preds = model.transform(test).select("features", "label", "rawPrediction", "probability", "prediction")
print("Sample predictions:")
preds.show(truncate=False)

# 8) convert vector UDTs to CSV-friendly types before writing
# vector -> array
to_array_udf = udf(lambda v: v.toArray().tolist() if v is not None else None, ArrayType(DoubleType()))
# probability -> probability of class 1
prob1_udf = udf(lambda v: float(v.toArray()[1]) if (v is not None and v.size > 1) else None, DoubleType())

preds_ready = (preds.withColumn("features_array", to_array_udf(col("features")))
                    .withColumn("probability_1", prob1_udf(col("probability")))
                    .select("features_array", "label", "prediction", "probability_1"))

print("Predictions prepared for saving (sample):")
preds_ready.show(truncate=False)

# 9) evaluate
evaluator = BinaryClassificationEvaluator(labelCol="label", rawPredictionCol="rawPrediction", metricName="areaUnderROC")
auc = None
try:
    auc = evaluator.evaluate(preds)
except Exception:
    auc = None

tp = preds.filter((col("label") == 1.0) & (col("prediction") == 1.0)).count()
tn = preds.filter((col("label") == 0.0) & (col("prediction") == 0.0)).count()
fp = preds.filter((col("label") == 0.0) & (col("prediction") == 1.0)).count()
fn = preds.filter((col("label") == 1.0) & (col("prediction") == 0.0)).count()
total = tp + tn + fp + fn
accuracy = (tp + tn) / total if total > 0 else None

print("\n=== METRICS ===")
print("AUC =", auc if auc is not None else "N/A")
print("Accuracy =", accuracy if accuracy is not None else "N/A")
print("Confusion: TP=%d TN=%d FP=%d FN=%d" % (tp, tn, fp, fn))

# 10) save model and predictions locally (folder names)
# decide where to write outputs
chosen_output_dir = None
if args.output_dir:
    chosen_output_dir = args.output_dir
elif os.path.exists("/opt") and os.access("/opt", os.W_OK):
    # If we're inside the containers where /opt is commonly mounted, prefer that
    chosen_output_dir = "/opt"

if chosen_output_dir:
    model_dir = os.path.join(chosen_output_dir, "logistic_regression_model")
    out_csv = os.path.join(chosen_output_dir, "predictions_csv")
    out_parquet = os.path.join(chosen_output_dir, "predictions_parquet")
else:
    model_dir = "logistic_regression_model"
    out_csv = "predictions_csv"
    out_parquet = "predictions_parquet"

print("Saving model to:", model_dir)
model.write().overwrite().save(model_dir)

print("Writing predictions to:", out_csv, "and", out_parquet)
# CSV doesn't support array types; convert the array to a string first
preds_csv = preds_ready.withColumn("features_str", concat_ws(",", col("features_array")))
# select CSV-friendly columns and write
preds_csv.select("features_str", "label", "prediction", "probability_1") \
    .coalesce(1).write.mode("overwrite").option("header", "true").csv(out_csv)

# Save full parquet (keeps typed columns)
preds_ready.write.mode("overwrite").parquet(out_parquet)

spark.stop()
