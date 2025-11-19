# Sales Prediction using Linear Regression - PySpark MLlib

## 🎯 Project Overview

This project implements a **Sales Prediction System** using **Linear Regression** with **Apache Spark MLlib** and **PySpark**. The system predicts customer revenue based on various customer features and behavioral patterns, enabling businesses to forecast sales and optimize marketing strategies.

### Key Features

- ✅ **Linear Regression Model** for continuous value prediction
- ✅ **Feature Selection** using correlation analysis to identify important features
- ✅ **Comprehensive Data Analysis** with exploratory data analysis (EDA)
- ✅ **Filter, GroupBy, and Aggregation** operations demonstrated
- ✅ **Feature Engineering** including categorical encoding
- ✅ **Model Evaluation** with multiple metrics (RMSE, MAE, R²)
- ✅ **Distributed Computing** using Apache Spark
- ✅ **Scalable Architecture** - works both locally and in Docker containers
- ✅ **Production-Ready** with model persistence and prediction export

---

## 📊 Dataset

### Dataset Information

- **File**: `data/customer_sales_data.csv`
- **Size**: 100 customer records
- **Features**: 12 features + 1 target variable
- **Target Variable**: `predicted_revenue` (continuous value)

### Features Description

| Feature | Type | Description |
|---------|------|-------------|
| `customer_id` | Integer | Unique customer identifier |
| `age` | Integer | Customer age |
| `annual_income` | Integer | Annual income in dollars |
| `spending_score` | Integer | Customer spending score (0-100) |
| `product_category` | String | Product category (Electronics, Clothing, Home) |
| `purchase_frequency` | Integer | Number of purchases per month |
| `avg_order_value` | Double | Average order value in dollars |
| `region` | String | Geographic region (North, South, East, West) |
| `membership_years` | Integer | Years of membership |
| `promotion_usage` | Integer | Number of promotions used |
| `website_visits` | Integer | Number of website visits per month |
| `last_purchase_days` | Integer | Days since last purchase |
| `predicted_revenue` | Double | Target: Predicted revenue (what we predict) |

### Sample Data

```
customer_id,age,annual_income,spending_score,product_category,purchase_frequency,avg_order_value,region,membership_years,promotion_usage,website_visits,last_purchase_days,predicted_revenue
1,25,15000,39,Electronics,5,250.50,North,2,3,45,15,1252.50
2,35,35000,81,Clothing,12,180.75,South,5,8,120,5,2169.00
...
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.7+
- Apache Spark 3.x
- PySpark
- Docker (for containerized execution)
- Docker Compose (for containerized execution)

### Installation

1. **Clone the repository** (if applicable)
   ```bash
   git clone <repository-url>
   cd docker-hadoop
   ```

2. **Install Python dependencies**
   ```bash
   pip install pyspark numpy pandas
   ```

3. **Start Docker containers** (for containerized execution)
   ```bash
   docker-compose up -d
   ```

### Running the Project

#### Option 1: Local Execution

```bash
python3 test_sales_prediction_local.py
```

Or run directly:
```bash
python3 scripts/sales_prediction.py \
    --input data/customer_sales_data.csv \
    --output results/sales_prediction_output \
    --local
```

#### Option 2: Docker Container Execution

```bash
./test_sales_prediction_container.sh
```

Or manually:
```bash
docker exec spark-master bash -c "
    cd /app/data && \
    /spark/bin/spark-submit \
        --master spark://spark-master:7077 \
        --files /app/data/data/customer_sales_data.csv \
        /app/data/scripts/sales_prediction.py \
        --input /app/data/data/customer_sales_data.csv \
        --output /app/data/results/sales_prediction_output \
        --container \
        --master spark://spark-master:7077
"
```

---

## 📁 Project Structure

```
docker-hadoop/
├── data/
│   └── customer_sales_data.csv          # Dataset
├── scripts/
│   └── sales_prediction.py              # Main ML pipeline script
├── results/
│   └── sales_prediction_output/         # Output directory
│       ├── linear_regression_model/     # Saved model
│       ├── predictions_csv/             # Predictions in CSV
│       ├── predictions_parquet/         # Predictions in Parquet
│       └── evaluation_summary.txt       # Evaluation metrics
├── test_sales_prediction_local.py       # Local test script
├── test_sales_prediction_container.sh   # Container test script
└── SALES_PREDICTION_README.md           # This file
```

---

## 🔬 Methodology

### 1. Data Exploration

The script performs comprehensive exploratory data analysis (EDA):

- **Dataset Overview**: Total records, features count
- **Schema Inspection**: Data types and structure
- **Statistical Summary**: Mean, std dev, min, max for numeric features
- **Missing Values**: Detection and handling
- **Target Variable Analysis**: Distribution and statistics

### 2. Data Preprocessing

- **Type Casting**: Ensure proper data types
- **Null Handling**: Remove null values
- **Data Quality Checks**: Filter unrealistic values
- **Data Cleaning**: Remove outliers and inconsistencies

### 3. Feature Selection

- **Correlation Analysis**: Calculate correlation between each feature and target variable
- **Feature Selection**: Select features with correlation >= threshold (default: 0.1)
- **Benefits**: 
  - Reduces model complexity
  - Improves training speed
  - Focuses on relevant features
  - Better model performance

### 4. Feature Engineering

- **Categorical Encoding**: 
  - String Indexing for categorical variables
  - One-Hot Encoding for better model performance
- **Feature Assembly**: Combine selected features into a single vector
- **Data Operations**: Demonstrates Filter, GroupBy, and Aggregation operations

### 5. Model Training

- **Algorithm**: Linear Regression
- **Hyperparameters**:
  - Max iterations: 100
  - Regularization (L2): 0.3
  - Elastic Net: 0.8
  - Solver: Normal equation
- **Train/Test Split**: 80/20 ratio
- **Random Seed**: 42
- **Features Used**: Selected features from feature selection step

### 6. Model Evaluation

Multiple evaluation metrics are calculated:

- **RMSE** (Root Mean Squared Error): Measures average prediction error
- **MAE** (Mean Absolute Error): Measures average absolute error
- **R²** (Coefficient of Determination): Measures model fit (0-1 scale)
- **Mean Percentage Error**: Percentage error in predictions

### 7. Model Interpretation

- **R² > 0.7**: Excellent model fit
- **R² > 0.5**: Good model fit
- **R² > 0.3**: Moderate model fit
- **R² < 0.3**: Poor model fit

---

## 📈 Results

### Model Performance

Based on the test dataset, the Linear Regression model achieved:

- **RMSE**: 421.28
- **MAE**: 339.75
- **R²**: 0.9513 (95.13% variance explained)
- **Mean Percentage Error**: 21.22%

### Interpretation

✅ **Excellent Model Fit**: The model explains **95.13%** of the variance in customer revenue, indicating a highly accurate prediction model.

### Sample Predictions

| Customer ID | Actual Revenue | Predicted Revenue | Error |
|------------|----------------|-------------------|-------|
| 4 | 4803.75 | 4607.40 | 196.35 |
| 37 | 3255.00 | 4029.86 | 774.86 |
| 80 | 1930.50 | 2147.77 | 217.27 |

---

## 🛠️ Implementation Details

### Technology Stack

- **Apache Spark**: Distributed computing framework
- **PySpark**: Python API for Spark
- **MLlib**: Machine learning library for Spark
- **Linear Regression**: Regression algorithm
- **VectorAssembler**: Feature vector assembly
- **StringIndexer**: Categorical variable indexing
- **OneHotEncoder**: Categorical variable encoding

### Key Components

1. **SparkSession**: Entry point for Spark functionality
2. **DataFrame**: Distributed data collection
3. **Pipeline**: ML pipeline for feature engineering
4. **LinearRegression**: Regression model
5. **RegressionEvaluator**: Model evaluation

### Code Structure

```python
# 1. Create Spark Session
spark = create_spark_session("SalesPrediction")

# 2. Load Data
data = spark.read.csv("customer_sales_data.csv", header=True)

# 3. Explore Data
data = explore_data(spark, data)

# 4. Preprocess Data
data = preprocess_data(data)

# 5. Create Features
final_data, feature_names = create_features(data)

# 6. Split Data
train_data, test_data = final_data.randomSplit([0.8, 0.2])

# 7. Train Model
model = train_model(train_data, test_data)

# 8. Evaluate Model
predictions, metrics = evaluate_model(model, test_data)

# 9. Save Results
save_results(model, predictions, metrics, output_dir, feature_names)
```

---

## 📊 Output Files

### 1. Model Files

- **Location**: `results/sales_prediction_output/linear_regression_model/`
- **Contents**: Saved MLlib model (can be loaded for future predictions)
- **Format**: Parquet files with model metadata

### 2. Predictions CSV

- **Location**: `results/sales_prediction_output/predictions_csv/`
- **Contents**: Predictions with actual and predicted values
- **Format**: CSV with headers
- **Columns**: `customer_id`, `predicted_revenue`, `prediction`

### 3. Predictions Parquet

- **Location**: `results/sales_prediction_output/predictions_parquet/`
- **Contents**: Predictions in efficient binary format
- **Format**: Parquet (optimized for large datasets)

### 4. Evaluation Summary

- **Location**: `results/sales_prediction_output/evaluation_summary.txt`
- **Contents**: Complete evaluation report with metrics
- **Format**: Text file

---

## 🎓 Educational Value

### Learning Objectives

This project demonstrates:

1. **Big Data Processing**: Using Apache Spark for distributed computing
2. **Machine Learning**: Implementing Linear Regression with MLlib
3. **Feature Engineering**: Categorical encoding and feature assembly
4. **Model Evaluation**: Multiple evaluation metrics
5. **Production Deployment**: Model persistence and prediction export
6. **Containerization**: Docker-based deployment

### Key Concepts

- **Linear Regression**: Predicts continuous values using linear relationships
- **Feature Selection**: Identifying important features using correlation analysis
- **Filter Operations**: Selecting data based on conditions
- **GroupBy Operations**: Grouping data by categories for analysis
- **Aggregation Operations**: Calculating summary statistics
- **Feature Engineering**: Transforming raw data into model-ready features
- **Model Evaluation**: Assessing model performance with multiple metrics
- **Distributed Computing**: Processing large datasets across multiple nodes
- **ML Pipeline**: Automated ML workflow

---

## 🔧 Advanced Usage

### Customizing Feature Selection

Edit `scripts/sales_prediction.py` to modify the correlation threshold:

```python
selected_features, correlation_df = perform_feature_selection(
    spark,
    data, 
    target_col="predicted_revenue", 
    correlation_threshold=0.1  # Change this value (0.0 to 1.0)
)
```

**Threshold Guidelines:**
- **0.0-0.1**: Very lenient (selects most features)
- **0.1-0.3**: Moderate (default, good balance)
- **0.3-0.5**: Strict (selects only highly correlated features)
- **0.5+**: Very strict (selects only very strong correlations)

### Customizing Hyperparameters

Edit `scripts/sales_prediction.py` to modify:

```python
lr = LinearRegression(
    featuresCol="features",
    labelCol="predicted_revenue",
    maxIter=100,           # Maximum iterations
    regParam=0.3,          # Regularization parameter
    elasticNetParam=0.8,   # Elastic net mixing parameter
    solver="normal"        # Solver algorithm
)
```

### Adding More Features

1. Add new columns to `customer_sales_data.csv`
2. Update feature list in `create_features()` function
3. Re-run the pipeline

### Using Saved Model

```python
from pyspark.ml.regression import LinearRegressionModel

# Load saved model
model = LinearRegressionModel.load("results/sales_prediction_output/linear_regression_model")

# Make predictions
predictions = model.transform(new_data)
```

---

## 🐛 Troubleshooting

### Issue: "No module named 'numpy'"

**Solution**: Install numpy in Spark containers
```bash
docker exec spark-master apk add --no-cache py3-numpy
```

### Issue: "File not found"

**Solution**: Check file paths and ensure data file exists
```bash
ls -la data/customer_sales_data.csv
```

### Issue: "Spark connection error"

**Solution**: Ensure Spark containers are running
```bash
docker-compose ps
docker-compose up -d
```

### Issue: "Low R² score"

**Solutions**:
- Add more features to the dataset
- Increase dataset size
- Try different hyperparameters
- Feature engineering (normalization, scaling)

---

## 📚 References

- [Apache Spark Documentation](https://spark.apache.org/docs/latest/)
- [PySpark MLlib Guide](https://spark.apache.org/docs/latest/ml-guide.html)
- [Linear Regression Documentation](https://spark.apache.org/docs/latest/ml-classification-regression.html#linear-regression)
- [MLlib Regression Evaluation](https://spark.apache.org/docs/latest/ml-evaluation.html#regression-evaluation)

---

## 📝 License

This project is for educational purposes.

---

## 👤 Author

Created as part of a Machine Learning course project using Apache Spark and PySpark MLlib.

---

## 🙏 Acknowledgments

- Apache Spark community for the excellent framework
- PySpark developers for the Python API
- MLlib team for the machine learning library

---

## 📞 Contact

For questions or issues, please refer to the project documentation or contact the course instructor.

---

**Last Updated**: November 2024

**Version**: 1.0

**Status**: ✅ Production Ready

