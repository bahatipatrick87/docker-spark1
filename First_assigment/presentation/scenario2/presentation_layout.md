# Customer Classification with PySpark ML
## PowerPoint Presentation Layout

1. Title Slide
   - Title: "Customer Classification using PySpark ML"
   - Subtitle: "A Distributed Machine Learning Implementation"
   - Student: Patrick Bahati
   - Date: November 2025

2. Overview (Slide 2)
   - Project Objective
   - Technology Stack
   - Implementation Highlights
   [Add architecture diagram]

3. Spark Standalone Cluster (Slide 3)
   [Add cluster diagram showing master-worker relationship]
   - 1 Spark Master (Manager)
   - 2 Spark Workers (Executors)
   - No Hadoop/HDFS dependency

4. Data Pipeline Overview (Slide 4)
   [Add flowchart]
   - Data Input
   - Feature Engineering
   - Model Training
   - Prediction & Evaluation
   - Multi-format Output

5. Feature Engineering Code (Slide 5)
   [Code snippet with syntax highlighting]
   ```python
   # Feature engineering
   assembler = VectorAssembler(
       inputCols=["age", "income", "gender"],
       outputCol="raw_features"
   )
   
   # Standardization
   scaler = StandardScaler(
       inputCol="raw_features",
       outputCol="features",
       withMean=True,
       withStd=True
   )
   ```

6. Model Training Code (Slide 6)
   ```python
   # Train Logistic Regression
   lr = LogisticRegression(
       featuresCol="features",
       labelCol="label",
       maxIter=100
   )
   model = lr.fit(train)
   
   # Make predictions
   predictions = model.transform(test)
   ```

7. Technical Challenge 1 (Slide 7)
   Data Distribution
   [Add diagram showing file distribution]
   ```python
   # File resolution logic
   if SparkFiles.get(local_csv):
       csv_path = SparkFiles.get(local_csv)
   elif os.path.exists(container_csv):
       csv_path = container_csv
   ```

8. Technical Challenge 2 (Slide 8)
   Complex Data Types
   [Add diagram showing type conversion]
   ```python
   # Convert vector to string for CSV
   preds_csv = preds_ready.withColumn(
       "features_str",
       concat_ws(",", col("features_array"))
   )
   ```

9. Results and Metrics (Slide 9)
   [Add metrics visualization]
   - AUC Score
   - Accuracy
   - Confusion Matrix
   [Add confusion matrix visualization]

10. Output Examples (Slide 10)
    [Add screenshot of output files]
    - CSV Output
    - Parquet Output
    - Saved Model Structure

11. Live Demo Setup (Slide 11)
    ```bash
    # Run on Spark cluster
    docker exec -it spark-master bash -c \
    "/spark/bin/spark-submit \
     --master spark://spark-master:7077 \
     /opt/scenario2_ml.py"
    ```
    [Add screenshot of successful run]

12. Future Improvements (Slide 12)
    - Cross-validation
    - Hyperparameter tuning
    - Performance optimization
    - Enhanced monitoring

13. Q&A (Slide 13)
    - Contact Information
    - Repository Link
    - References