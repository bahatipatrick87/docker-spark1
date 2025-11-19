# Technical Challenges & Solutions

## 1. Data Distribution in Spark Standalone

### Challenge
Ensuring input data (`customer_data.csv`) is accessible to all executor nodes in the Spark standalone cluster.

### Solution
Implemented robust file resolution logic:
```python
# Try SparkFiles (--files distribution)
sparkfile_path = SparkFiles.get(local_csv)
if sparkfile_path and os.path.exists(sparkfile_path):
    csv_path = sparkfile_path
# Try local working directory
elif os.path.exists(local_csv):
    csv_path = local_csv
# Try container-mounted path
elif os.path.exists(container_csv):
    csv_path = container_csv
else:
    sys.exit("Data file not found")
```

## 2. Complex Data Types in CSV Output

### Challenge
CSV format doesn't support complex types like `ARRAY<DOUBLE>` for feature vectors.

### Solution
Implemented type conversion pipeline:
```python
# Convert vector to array
to_array_udf = udf(
    lambda v: v.toArray().tolist() if v else None,
    ArrayType(DoubleType())
)

# Convert array to string for CSV
preds_csv = preds_ready.withColumn(
    "features_str",
    concat_ws(",", col("features_array"))
)
```

## 3. Output Path Configuration

### Challenge
Different environments (local/container) need different output paths.

### Solution
Added configurable output directory with smart defaults:
```python
if args.output_dir:
    chosen_output_dir = args.output_dir
elif os.path.exists("/opt") and os.access("/opt", os.W_OK):
    # Prefer /opt in containers
    chosen_output_dir = "/opt"
else:
    # Fall back to working directory
    chosen_output_dir = "."

model_dir = os.path.join(chosen_output_dir, 
                        "logistic_regression_model")
```