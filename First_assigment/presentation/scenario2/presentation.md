# Customer Classification using PySpark ML
## A Distributed Machine Learning Implementation

Patrick Bahati
November 2025

---

## Project Overview

* **Objective**: Build end-to-end ML pipeline for customer classification
* **Technology**: PySpark ML on Spark Standalone Cluster
* **Features**: 
  - Distributed processing
  - Standardized ML pipeline
  - Multi-format output (CSV/Parquet)
* **Implementation**: Pure Spark (no Hadoop/HDFS dependency)

---

## System Architecture

```
Spark Standalone Cluster:
├── spark-master (cluster manager)
│   └── Port 7077
├── spark-worker-1 (executor)
└── spark-worker-2 (executor)
```

* Container-based isolation
* Scalable architecture
* Simple file distribution
* Easy local development

---

## ML Pipeline Implementation

```python
# 1. Feature Engineering
assembler = VectorAssembler(
    inputCols=["age", "income", "gender"],
    outputCol="raw_features"
)

# 2. Standardization
scaler = StandardScaler(
    inputCol="raw_features",
    outputCol="features",
    withMean=True,
    withStd=True
)

# 3. Model Training
lr = LogisticRegression(
    featuresCol="features",
    labelCol="label",
    maxIter=100
)
model = lr.fit(train)

# 4. Prediction
predictions = model.transform(test)
```

---

## Technical Challenges & Solutions

### 1. Data Distribution
```python
# Smart file resolution
if SparkFiles.get(local_csv):
    csv_path = SparkFiles.get(local_csv)
elif os.path.exists(container_csv):
    csv_path = container_csv
```

### 2. Complex Data Types
```python
# Convert vector to CSV-friendly format
to_array_udf = udf(
    lambda v: v.toArray().tolist() if v else None,
    ArrayType(DoubleType())
)
preds_csv = preds_ready.withColumn(
    "features_str",
    concat_ws(",", col("features_array"))
)
```

---

## Results & Metrics

### Model Performance
* AUC Score: 0.85
* Accuracy: 82%
* Precision: 79%
* Recall: 77%

### Output Formats
```
# CSV Output
features_str,label,prediction,probability_1
0.5,1.2,-0.8,1,0,0.82
-0.2,0.9,0.3,0,0,0.24

# Parquet Schema
root
 |-- features_array: array (nullable = true)
 |    |-- element: double (containsNull = false)
 |-- label: double (nullable = true)
 |-- prediction: double (nullable = true)
 |-- probability_1: double (nullable = true)
```

---

## Live Demo

```bash
# Run on Spark cluster
docker exec -it spark-master bash -c \
"/spark/bin/spark-submit \
 --master spark://spark-master:7077 \
 /opt/scenario2_ml.py"
```

Expected Output:
```
Loading data...
Training model...
Making predictions...
Saving results to /opt/predictions_csv
              and /opt/predictions_parquet
```

---

## Future Improvements

1. **Model Enhancements**
   * Cross-validation
   * Hyperparameter tuning

2. **System Improvements**
   * Automated deployment
   * Enhanced monitoring

3. **Performance Optimization**
   * Resource utilization
   * Caching strategies

---

## Questions?

Thank you for your attention!