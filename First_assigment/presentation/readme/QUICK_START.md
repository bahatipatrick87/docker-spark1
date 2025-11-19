# Sales Prediction - Quick Start Guide

##  Get Started in 5 Minutes

This guide will help you quickly run the Sales Prediction project using Linear Regression with PySpark MLlib.

---

## 📋 Prerequisites

Before you begin, ensure you have:

- **Python 3.7+** installed
- **PySpark** installed (`pip install pyspark`)
- **Docker & Docker Compose** (for containerized execution)
- **Data file**: `data/customer_sales_data.csv` (included in project)

---

## ⚡ Quick Start - Local Execution

### Step 1: Install Dependencies

```bash
pip install pyspark numpy pandas
```

### Step 2: Run the Project

```bash
python3 test_sales_prediction_local.py
```

### Step 3: Check Results

```bash
# View evaluation summary
cat results/sales_prediction_output/evaluation_summary.txt

# View all predictions (100 records)
head -20 results/sales_prediction_output/predictions_all_csv/part-*.csv

# View test set predictions (17 records)
cat results/sales_prediction_output/predictions_csv/part-*.csv
```

**Expected Output:**
- ✅ Model trained successfully
- ✅ R² Score: ~0.95 (95% variance explained)
- ✅ Predictions saved for all 100 customers
- ✅ Model saved for future use

---

## 🐳 Quick Start - Docker Container Execution

### Step 1: Start Docker Containers

```bash
# Start all containers (Spark cluster, Hadoop, etc.)
docker-compose up -d

# Wait for containers to be ready (about 30 seconds)
sleep 30

# Check container status
docker ps
```

### Step 2: Run the Project

```bash
# Run the sales prediction script in container
./test_sales_prediction_container.sh
```

### Step 3: Check Results

```bash
# View evaluation summary
cat results/sales_prediction_output/evaluation_summary.txt

# View predictions
cat results/sales_prediction_output/predictions_all_csv/part-*.csv
```

### Step 4: Stop Containers (Optional)

```bash
# Stop all containers
docker-compose down
```

---

## 📊 Expected Results

### Model Performance

- **R² Score**: 0.9513 (95.13% variance explained)
- **RMSE**: 421.28 (Root Mean Squared Error)
- **MAE**: 339.75 (Mean Absolute Error)
- **Mean Percentage Error**: 21.22%

### Output Files

All files are saved in `results/sales_prediction_output/`:

1. **`evaluation_summary.txt`** - Complete evaluation report with metrics
2. **`predictions_all_csv/`** - Predictions for all 100 customers (CSV format)
3. **`predictions_all_parquet/`** - Predictions for all 100 customers (Parquet format)
4. **`predictions_csv/`** - Test set predictions (17 records) for evaluation
5. **`predictions_parquet/`** - Test set predictions (Parquet format)
6. **`linear_regression_model/`** - Saved MLlib model (can be loaded for future predictions)

---

## 🎯 Key Features

✅ **Linear Regression** - Predicts customer revenue accurately  
✅ **Feature Selection** - Correlation analysis to identify important features  
✅ **Filter, GroupBy, Aggregation** - Demonstrates key Spark operations  
✅ **Distributed Computing** - Uses Apache Spark for scalability  
✅ **Feature Engineering** - Categorical encoding and feature assembly  
✅ **Model Evaluation** - Multiple metrics (RMSE, MAE, R²)  
✅ **Production Ready** - Saved model and predictions export  
✅ **Comprehensive Output** - Predictions for all customers + test set  

---

## 📁 Project Structure

```
docker-spark/
├── data/
│   └── customer_sales_data.csv          # Input dataset (100 records)
├── scripts/
│   └── sales_prediction.py              # Main ML pipeline script
├── results/
│   └── sales_prediction_output/         # Output directory
│       ├── evaluation_summary.txt       # Evaluation metrics
│       ├── predictions_all_csv/         # All predictions (100 records)
│       ├── predictions_all_parquet/     # All predictions (Parquet)
│       ├── predictions_csv/             # Test set predictions (17 records)
│       ├── predictions_parquet/         # Test set predictions (Parquet)
│       └── linear_regression_model/     # Saved MLlib model
├── test_sales_prediction_local.py       # Local test script
├── test_sales_prediction_container.sh   # Container test script
└── QUICK_START.md                       # This file
```

---

## 🔍 Understanding the Output

### Evaluation Summary

The `evaluation_summary.txt` file contains:
- Model information (algorithm, features, intercept)
- Evaluation metrics (RMSE, MAE, R²)
- Model interpretation
- Output file locations

### Predictions CSV

The predictions CSV files contain:
- `customer_id` - Customer identifier
- `predicted_revenue` - Actual revenue (ground truth)
- `prediction` - Model's predicted revenue

### Model Files

The saved model in `linear_regression_model/` can be loaded and used for future predictions:

```python
from pyspark.ml.regression import LinearRegressionModel

# Load saved model
model = LinearRegressionModel.load("results/sales_prediction_output/linear_regression_model")

# Make predictions on new data
predictions = model.transform(new_data)
```

---

## 🆘 Troubleshooting

### Issue: "No module named 'pyspark'"

**Solution:**
```bash
pip install pyspark numpy pandas
```

### Issue: "File not found: customer_sales_data.csv"

**Solution:**
```bash
# Check if data file exists
ls -la data/customer_sales_data.csv

# If missing, ensure you're in the project root directory
cd /path/to/docker-spark
```

### Issue: "Docker containers not running"

**Solution:**
```bash
# Start containers
docker-compose up -d

# Check container status
docker ps

# If containers fail to start, check logs
docker-compose logs
```

### Issue: "numpy missing in container"

**Solution:**
The test script automatically installs numpy, but if you encounter issues:
```bash
docker exec spark-master apk add --no-cache py3-numpy
docker exec spark-worker-1 apk add --no-cache py3-numpy
docker exec spark-worker-2 apk add --no-cache py3-numpy
```

### Issue: "Container name conflict"

**Solution:**
```bash
# Stop and remove existing containers
docker-compose down

# Remove specific containers if needed
docker stop spark-master spark-worker-1 spark-worker-2
docker rm spark-master spark-worker-1 spark-worker-2

# Start fresh
docker-compose up -d
```

### Issue: "Low R² score"

**Possible causes:**
- Small dataset (100 records)
- Missing important features
- Data quality issues

**Solutions:**
- Add more features to the dataset
- Increase dataset size
- Try different hyperparameters
- Check data quality and outliers

---

## 📚 Next Steps

### Explore the Code

1. **Read the main script**: `scripts/sales_prediction.py`
   - Understand the ML pipeline
   - See how features are engineered
   - Learn about model training and evaluation

2. **Modify hyperparameters**: Edit `scripts/sales_prediction.py`
   ```python
   lr = LinearRegression(
       maxIter=100,           # Change iterations
       regParam=0.3,          # Change regularization
       elasticNetParam=0.8,   # Change elastic net
   )
   ```

3. **Add more features**: Update the dataset and feature list

### View Results

1. **Check predictions**: Open CSV files to see predictions
2. **Compare actual vs predicted**: Analyze prediction accuracy
3. **Load the model**: Use saved model for new predictions

### Read Documentation

- **Full README**: `SALES_PREDICTION_README.md` - Comprehensive documentation
- **Presentation**: `SALES_PREDICTION_PRESENTATION.md` - Presentation slides
- **Project Summary**: `PROJECT_SUMMARY.md` - Project overview

---

## 🎓 Learning Objectives

This project demonstrates:

1. **Big Data Processing** - Using Apache Spark for distributed computing
2. **Feature Selection** - Correlation analysis for feature importance
3. **Data Operations** - Filter, GroupBy, and Aggregation operations
4. **Machine Learning** - Implementing Linear Regression with MLlib
5. **Feature Engineering** - Categorical encoding and feature assembly
6. **Model Evaluation** - Multiple evaluation metrics (RMSE, MAE, R²)
7. **Production Deployment** - Model persistence and prediction export
8. **Containerization** - Docker-based deployment

---

## ✅ Verification Checklist

After running the project, verify:

- [ ] Model trained successfully (R² > 0.7)
- [ ] Predictions generated for all 100 customers
- [ ] Test set predictions saved (17 records)
- [ ] All predictions saved (100 records)
- [ ] Model saved in `linear_regression_model/`
- [ ] Evaluation summary created
- [ ] Output files contain data (not empty)

---

## 🎉 Success!

If you see:
- ✅ Model training completed
- ✅ R² Score: ~0.95
- ✅ Predictions saved for all customers
- ✅ Model saved successfully

**Congratulations!** Your Sales Prediction model is ready to use! 🚀

---

## 📞 Need Help?

- Check the **full README**: `SALES_PREDICTION_README.md`
- Review **troubleshooting section** above
- Check **container logs**: `docker-compose logs`
- Verify **data file**: `data/customer_sales_data.csv`

---

**Last Updated**: November 2024  
**Version**: 1.0  
**Status**: ✅ Production Ready

