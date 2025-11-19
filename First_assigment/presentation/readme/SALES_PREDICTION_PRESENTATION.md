# Sales Prediction using Linear Regression
## Apache Spark MLlib & PySpark

---

## Slide 1: Title Slide

# Sales Prediction using Linear Regression
### Apache Spark MLlib & PySpark

**Machine Learning Project**

**Course**: [Your Course Name]  
**Student**: [Your Name]  
**Date**: November 2024

---

## Slide 2: Agenda

# Agenda

1. **Introduction & Problem Statement**
2. **Dataset Overview**
3. **Methodology & Architecture**
4. **Implementation Details**
5. **Results & Evaluation**
6. **Conclusion & Future Work**

---

## Slide 3: Introduction

# Introduction

## Problem Statement

**Business Challenge**: 
- Predict customer revenue to optimize marketing strategies
- Forecast sales for better inventory management
- Identify high-value customers

**Solution**: 
- Machine Learning model using **Linear Regression**
- Distributed computing with **Apache Spark**
- Scalable ML pipeline with **PySpark MLlib**

---

## Slide 4: Why Linear Regression?

# Why Linear Regression?

✅ **Suitable for Continuous Prediction**
- Predicts revenue (continuous value)
- Not binary classification

✅ **Interpretable Results**
- Easy to understand relationships
- Clear coefficients and intercept

✅ **Fast Training**
- Efficient algorithm
- Works well with Spark's distributed computing

✅ **Baseline Model**
- Good starting point
- Can be improved with ensemble methods

---

## Slide 5: Technology Stack

# Technology Stack

## Core Technologies

- **Apache Spark 3.x**: Distributed computing framework
- **PySpark**: Python API for Spark
- **MLlib**: Machine learning library
- **Linear Regression**: Regression algorithm

## Infrastructure

- **Docker**: Containerization
- **Spark Cluster**: Master-Worker architecture
- **HDFS**: Distributed file system (optional)

---

## Slide 6: Dataset Overview

# Dataset Overview

## Dataset Characteristics

- **Size**: 100 customer records
- **Features**: 12 features + 1 target variable
- **Target**: `predicted_revenue` (continuous)

## Feature Categories

**Demographic Features**:
- Age, Annual Income, Region

**Behavioral Features**:
- Spending Score, Purchase Frequency
- Website Visits, Last Purchase Days

**Product Features**:
- Product Category, Average Order Value

**Engagement Features**:
- Membership Years, Promotion Usage

---

## Slide 7: Dataset Sample

# Dataset Sample

| Customer ID | Age | Income | Spending Score | Category | Frequency | Revenue |
|------------|-----|--------|----------------|----------|-----------|---------|
| 1 | 25 | 15000 | 39 | Electronics | 5 | 1252.50 |
| 2 | 35 | 35000 | 81 | Clothing | 12 | 2169.00 |
| 3 | 45 | 86000 | 6 | Home | 2 | 900.00 |

**Key Statistics**:
- Revenue Range: $650 - $8,336
- Mean Revenue: ~$3,200
- Standard Deviation: ~$2,100

---

## Slide 8: Methodology

# Methodology

## ML Pipeline Stages

1. **Data Exploration** (EDA)
   - Statistical analysis
   - Missing value detection
   - Data quality checks

2. **Data Preprocessing**
   - Type casting
   - Null handling
   - Data cleaning

3. **Feature Engineering**
   - Categorical encoding
   - Feature assembly
   - Vector creation

4. **Model Training**
   - Linear Regression
   - Hyperparameter tuning
   - Train/Test split (80/20)

5. **Model Evaluation**
   - Multiple metrics
   - Performance analysis
   - Interpretation

---

## Slide 9: Feature Engineering

# Feature Engineering

## Categorical Encoding

**String Indexing**:
- Convert categorical to numeric indices
- Examples: "Electronics" → 0, "Clothing" → 1

**One-Hot Encoding**:
- Create binary columns for each category
- Prevents ordinal bias
- Improves model performance

## Feature Assembly

- Combine all features into a single vector
- 9 numeric features + 2 encoded categorical features
- **Total**: 11 features in feature vector

---

## Slide 10: Model Architecture

# Model Architecture

## Linear Regression Model

**Formula**: 
```
Revenue = β₀ + β₁×Age + β₂×Income + ... + βₙ×Featureₙ + ε
```

**Hyperparameters**:
- Max Iterations: 100
- Regularization (L2): 0.3
- Elastic Net: 0.8
- Solver: Normal equation

**Train/Test Split**:
- Training: 80% (80 records)
- Testing: 20% (20 records)
- Random Seed: 42

---

## Slide 11: Implementation

# Implementation

## Code Structure

```python
# 1. Load Data
data = spark.read.csv("customer_sales_data.csv")

# 2. Explore & Preprocess
data = explore_data(spark, data)
data = preprocess_data(data)

# 3. Feature Engineering
final_data, features = create_features(data)

# 4. Train Model
model = LinearRegression().fit(train_data)

# 5. Evaluate
predictions = model.transform(test_data)
metrics = evaluate_model(predictions)
```

## Distributed Computing

- **Spark Cluster**: Master + 2 Workers
- **Parallel Processing**: Distributed data processing
- **Scalability**: Handles large datasets

---

## Slide 12: Results - Model Performance

# Results: Model Performance

## Evaluation Metrics

| Metric | Value | Interpretation |
|--------|-------|----------------|
| **RMSE** | 421.28 | Average prediction error |
| **MAE** | 339.75 | Mean absolute error |
| **R²** | **0.9513** | **95.13% variance explained** |
| **MPE** | 21.22% | Mean percentage error |

## Model Interpretation

✅ **Excellent Model Fit**
- R² = 0.9513 (> 0.7 threshold)
- Model explains **95.13%** of revenue variance
- Highly accurate predictions

---

## Slide 13: Results - Sample Predictions

# Results: Sample Predictions

## Prediction Examples

| Customer ID | Actual Revenue | Predicted Revenue | Error | Error % |
|------------|----------------|-------------------|-------|---------|
| 4 | $4,803.75 | $4,607.40 | $196.35 | 4.1% |
| 37 | $3,255.00 | $4,029.86 | $774.86 | 23.8% |
| 80 | $1,930.50 | $2,147.77 | $217.27 | 11.3% |
| 41 | $1,380.00 | $1,387.09 | $7.09 | 0.5% |

**Average Error**: 21.22%  
**Most Predictions**: Within 20% of actual values

---

## Slide 14: Key Insights

# Key Insights

## Business Value

1. **Revenue Prediction**
   - Accurate forecasting (95% R²)
   - Enables better planning

2. **Customer Segmentation**
   - Identify high-value customers
   - Targeted marketing strategies

3. **Resource Optimization**
   - Optimize inventory
   - Allocate marketing budget

## Technical Achievements

- ✅ Distributed ML pipeline
- ✅ Scalable architecture
- ✅ Production-ready model
- ✅ Comprehensive evaluation

---

## Slide 15: Architecture Diagram

# System Architecture

```
┌─────────────────┐
│   Data Source   │
│  (CSV File)     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Spark Cluster  │
│  ┌───────────┐  │
│  │  Master   │  │
│  └─────┬─────┘  │
│        │        │
│  ┌─────┴─────┐  │
│  │ Workers   │  │
│  │ (x2)      │  │
│  └───────────┘  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  ML Pipeline    │
│  - EDA          │
│  - Preprocessing│
│  - Feature Eng. │
│  - Training     │
│  - Evaluation   │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Output Files   │
│  - Model        │
│  - Predictions  │
│  - Metrics      │
└─────────────────┘
```

---

## Slide 16: Deployment

# Deployment Options

## Local Execution

```bash
python3 scripts/sales_prediction.py \
    --input data/customer_sales_data.csv \
    --output results/sales_prediction_output \
    --local
```

## Container Execution

```bash
docker-compose up -d
./test_sales_prediction_container.sh
```

## Benefits

- ✅ **Portability**: Works in any environment
- ✅ **Scalability**: Distributed processing
- ✅ **Reproducibility**: Consistent results

---

## Slide 17: Output Files

# Output Files

## Generated Artifacts

1. **Trained Model**
   - Location: `linear_regression_model/`
   - Format: MLlib model (Parquet)
   - Usage: Load for predictions

2. **Predictions**
   - CSV format: Human-readable
   - Parquet format: Efficient storage
   - Includes: Actual vs Predicted values

3. **Evaluation Report**
   - Text file with all metrics
   - Model interpretation
   - Performance summary

---

## Slide 18: Challenges & Solutions

# Challenges & Solutions

## Challenges Faced

1. **Data Quality**
   - Solution: Comprehensive data cleaning
   - Result: Clean, reliable dataset

2. **Feature Engineering**
   - Solution: Categorical encoding
   - Result: Better model performance

3. **Model Tuning**
   - Solution: Hyperparameter optimization
   - Result: R² = 0.95

4. **Deployment**
   - Solution: Docker containerization
   - Result: Portable, scalable system

---

## Slide 19: Future Improvements

# Future Improvements

## Model Enhancements

1. **Advanced Algorithms**
   - Random Forest Regression
   - Gradient Boosting
   - Neural Networks

2. **Feature Engineering**
   - Feature selection
   - Polynomial features
   - Interaction terms

3. **Hyperparameter Tuning**
   - Grid search
   - Cross-validation
   - Automated tuning

## Infrastructure

1. **Real-time Prediction**
   - Streaming data processing
   - Online learning

2. **Model Monitoring**
   - Performance tracking
   - Drift detection

---

## Slide 20: Conclusion

# Conclusion

## Project Summary

✅ **Successfully implemented** Linear Regression model for sales prediction  
✅ **Achieved excellent performance** with R² = 0.95  
✅ **Built scalable system** using Apache Spark  
✅ **Production-ready** with model persistence  

## Key Takeaways

- Linear Regression is effective for revenue prediction
- Feature engineering significantly improves performance
- Distributed computing enables scalability
- Comprehensive evaluation ensures model quality

## Business Impact

- Accurate revenue forecasting
- Better customer segmentation
- Optimized marketing strategies
- Improved business decisions

---

## Slide 21: Questions & Discussion

# Questions & Discussion

## Thank You!

**Questions?**

**Contact**: [Your Email]  
**Repository**: [GitHub Link]  
**Documentation**: See README.md

---

## Appendix: Technical Details

# Technical Details

## Spark Configuration

- **Master**: spark://spark-master:7077
- **Workers**: 2 worker nodes
- **Memory**: 4GB per executor
- **Cores**: 2 cores per executor

## Model Parameters

- **Algorithm**: Linear Regression
- **Regularization**: L2 (Ridge)
- **Elastic Net**: 0.8
- **Max Iterations**: 100
- **Solver**: Normal equation

## Evaluation Metrics

- **RMSE**: Root Mean Squared Error
- **MAE**: Mean Absolute Error
- **R²**: Coefficient of Determination
- **MPE**: Mean Percentage Error

---

## Appendix: Code Snippets

# Key Code Snippets

## Model Training

```python
lr = LinearRegression(
    featuresCol="features",
    labelCol="predicted_revenue",
    maxIter=100,
    regParam=0.3,
    elasticNetParam=0.8
)
model = lr.fit(train_data)
```

## Model Evaluation

```python
evaluator = RegressionEvaluator(
    labelCol="predicted_revenue",
    predictionCol="prediction",
    metricName="r2"
)
r2 = evaluator.evaluate(predictions)
```

---

## Appendix: Results Visualization

# Results Summary

## Performance Metrics

- **RMSE**: 421.28 (low error)
- **MAE**: 339.75 (accurate predictions)
- **R²**: 0.9513 (excellent fit)
- **MPE**: 21.22% (acceptable error rate)

## Model Quality

✅ **Excellent**: R² > 0.7  
✅ **Reliable**: Consistent predictions  
✅ **Production-Ready**: Saved model for deployment  

---

## End of Presentation

# Thank You!

**Sales Prediction using Linear Regression**  
**Apache Spark MLlib & PySpark**

**Questions & Discussion Welcome!**


