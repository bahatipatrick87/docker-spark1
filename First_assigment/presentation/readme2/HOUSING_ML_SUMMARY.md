# Housing Price Prediction with Spark MLlib - Project Summary

## Project Overview

This project implements a complete machine learning pipeline using Spark MLlib for housing price prediction. It demonstrates key Spark operations including feature selection, filtering, groupBy, aggregation, and linear regression.

## Key Features

### ✅ Machine Learning
- **Model**: Linear Regression using Spark MLlib
- **Feature Selection**: Correlation-based feature selection
- **Feature Engineering**: Standardization, categorical encoding
- **Model Evaluation**: RMSE and R² metrics
- **Predictions**: Generates and saves predictions

### ✅ Data Operations
- **Filtering**: Multiple filtering operations (price range, year, waterfront, etc.)
- **GroupBy**: Grouping by city, neighborhood, bedrooms, etc.
- **Aggregation**: Statistical aggregations (avg, min, max, stddev, count)
- **Exploratory Data Analysis**: Data exploration and statistics

### ✅ Execution Modes
- **Local Mode**: Runs on local Spark cluster
- **Docker Mode**: Runs on distributed Spark cluster in Docker containers

## Project Structure

```
docker-spark/
├── scripts/
│   └── housing_ml.py              # Main MLlib script (493 lines, 9 functions)
├── data/
│   └── housing_dataset.csv        # Housing dataset (~50,000 records)
├── results/
│   └── housing_ml_output/         # Output directory
├── test_housing_ml_local.py       # Local test script
├── test_housing_ml_container.sh   # Docker test script
├── HOUSING_ML_README.md           # Full documentation
├── HOUSING_ML_QUICKSTART.md       # Quick start guide
└── HOUSING_ML_SUMMARY.md          # This file
```

## Script Functions

1. **`load_and_explore_data()`**: Loads and explores the dataset
2. **`filter_data()`**: Demonstrates various filtering operations
3. **`groupby_aggregation()`**: Performs groupBy and aggregation operations
4. **`feature_selection()`**: Performs correlation-based feature selection
5. **`prepare_features()`**: Prepares features for ML model
6. **`train_linear_regression()`**: Trains Linear Regression model
7. **`create_spark_session()`**: Creates Spark session
8. **`get_file_path()`**: Resolves file paths for local/container execution
9. **`main()`**: Main function that orchestrates the pipeline

## Dataset Information

- **Size**: ~50,000 records
- **Features**: 22 features (numeric and categorical)
- **Target**: `price` (house price)
- **Source**: Housing dataset with property details

### Features
- Numeric: bedrooms, bathrooms, sqft_living, sqft_lot, floors, etc.
- Categorical: city, neighborhood
- Target: price

## Usage Examples

### Local Execution
```bash
python3 test_housing_ml_local.py
```

### Docker Container Execution
```bash
./test_housing_ml_container.sh
```

### Direct Execution
```bash
python3 scripts/housing_ml.py \
    --input data/housing_dataset.csv \
    --output results/housing_ml_output \
    --local
```

## Outputs

### Console Output
- Dataset statistics
- Filtering results
- Aggregation results
- Feature selection results
- Model evaluation metrics

### File Outputs
- `predictions/`: Parquet file with predictions
- `evaluation_summary.txt`: Model evaluation summary

## Key Operations Demonstrated

### 1. Filtering Operations
- Filter by price range ($500,000 - $1,000,000)
- Filter by year built (after 2000)
- Filter by waterfront properties
- Filter by bedrooms/bathrooms
- Filter by city

### 2. GroupBy and Aggregation
- Average price by city
- Average price by neighborhood
- Statistics by number of bedrooms
- Statistics by condition and grade
- Statistics by waterfront and view
- Year built analysis (by decade)

### 3. Feature Selection
- Correlation analysis with target variable
- Top features by correlation
- Feature selection based on correlation threshold (>= 0.1)

### 4. Machine Learning
- Feature standardization
- Linear Regression model training
- Model evaluation (RMSE, R²)
- Feature importance analysis
- Prediction generation

## Model Evaluation

The script evaluates the model using:
- **RMSE** (Root Mean Squared Error): Lower is better
- **R²** (R-squared): Higher is better (0-1)

## Performance

- **Dataset Size**: ~50,000 records
- **Execution Time**: ~2-5 minutes (depending on resources)
- **Local Mode**: Suitable for development and testing
- **Docker Mode**: Distributed execution with multiple workers

## Requirements

### Local Mode
- Python 3.7+
- PySpark 3.3.0+

### Docker Mode
- Docker and Docker Compose
- Spark cluster running in Docker containers

## Testing

### Local Testing
```bash
# Verify script compiles
python3 -m py_compile scripts/housing_ml.py

# Run local test
python3 test_housing_ml_local.py
```

### Docker Testing
```bash
# Start Spark cluster
docker-compose up -d

# Run container test
./test_housing_ml_container.sh
```

## Next Steps

1. **Experiment with Different Models**:
   - Random Forest Regression
   - Gradient Boosted Trees
   - Neural Networks

2. **Hyperparameter Tuning**:
   - Grid search
   - Cross-validation
   - Parameter optimization

3. **Feature Engineering**:
   - Polynomial features
   - Interaction features
   - Domain-specific features

4. **Model Improvement**:
   - Feature scaling optimization
   - Regularization tuning
   - Ensemble methods

## Documentation

- **Full Documentation**: `HOUSING_ML_README.md`
- **Quick Start Guide**: `HOUSING_ML_QUICKSTART.md`
- **Code Comments**: Inline comments in `scripts/housing_ml.py`

## Summary

This project successfully demonstrates:
✅ Large dataset processing with Spark  
✅ Feature selection and engineering  
✅ Filtering and aggregation operations  
✅ Machine learning with MLlib  
✅ Linear Regression model training  
✅ Model evaluation and prediction  
✅ Local and Docker execution  

The project is ready for use and can be extended with additional features and models.

