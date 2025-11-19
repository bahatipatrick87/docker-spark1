# Housing Price Prediction with Spark MLlib

This project demonstrates advanced machine learning using Spark MLlib with a large housing dataset. It includes **dual-model training** (Linear Regression and Random Forest), comprehensive model comparison, feature engineering, feature selection, filtering, groupBy, and aggregation operations.

## Project Overview

- **Dataset**: Housing dataset with ~50,000 records
- **Models**: **Linear Regression** and **Random Forest** (both trained and compared)
- **Feature Engineering**: Advanced feature creation to improve accuracy
- **Operations**: Feature selection, filtering, groupBy, aggregation, model comparison
- **Execution**: Supports both local and Docker container execution
- **Output**: Comprehensive comparison reports, metrics, and predictions for both models

## Features

### 1. Feature Selection
- Correlation-based feature selection
- Feature importance analysis
- Automatic selection of top correlated features

### 2. Filtering Operations
- Filter by price range
- Filter by year built
- Filter by waterfront properties
- Filter by bedrooms/bathrooms
- Filter by city

### 3. GroupBy and Aggregation
- Average price by city
- Average price by neighborhood
- Statistics by number of bedrooms
- Statistics by condition and grade
- Statistics by waterfront and view
- Year built analysis (by decade)

### 4. Feature Engineering
- Price per square foot calculation
- Total rooms (bedrooms + bathrooms)
- Living area ratio
- Property age calculation
- Grade per square foot
- Automatic handling of infinite and null values

### 5. Machine Learning - Dual Model Approach
- **Linear Regression Model**
  - Feature standardization
  - Elastic net regularization
  - Model evaluation (RMSE, R², MAE)
  - Feature importance analysis
  - Prediction generation
  
- **Random Forest Model**
  - Optimized hyperparameters (50 trees, max depth 10)
  - Feature importance analysis
  - Model evaluation (RMSE, R², MAE)
  - Prediction generation
  
- **Model Comparison**
  - Side-by-side performance metrics
  - Overall winner determination
  - Comprehensive comparison reports (TXT and JSON)
  - Detailed recommendations

## Dataset

The housing dataset (`data/housing_dataset.csv`) contains the following features:
- `id`: Property ID
- `bedrooms`: Number of bedrooms
- `bathrooms`: Number of bathrooms
- `sqft_living`: Square footage of living area
- `sqft_lot`: Square footage of lot
- `floors`: Number of floors
- `waterfront`: Waterfront property (0 or 1)
- `view`: View quality (0-4)
- `condition`: Condition rating (1-5)
- `grade`: Grade rating (1-13)
- `sqft_above`: Square footage above ground
- `sqft_basement`: Square footage of basement
- `yr_built`: Year built
- `yr_renovated`: Year renovated
- `zipcode`: Zip code
- `lat`: Latitude
- `long`: Longitude
- `sqft_living15`: Square footage of living area (2015)
- `sqft_lot15`: Square footage of lot (2015)
- `city`: City name
- `neighborhood`: Neighborhood name
- `price`: Target variable (house price)

## Installation

### Prerequisites
- Python 3.7+
- PySpark 3.3.0+
- Docker and Docker Compose (for container execution)

### Local Setup
```bash
# Install PySpark (if not already installed)
pip install pyspark
```

### Docker Setup
```bash
# Start Spark cluster
docker-compose up -d

# Check if containers are running
docker ps
```

## Usage

### Local Execution

Run the script locally:
```bash
python3 test_housing_ml_local.py
```

Or run directly:
```bash
python3 scripts/housing_ml.py \
    --input data/housing_dataset.csv \
    --output results/housing_ml_output \
    --local
```

### Docker Container Execution

Run the script in Docker container:
```bash
./test_housing_ml_container.sh
```

Or run directly:
```bash
docker exec spark-master bash -c "
    cd /app/data && \
    /spark/bin/spark-submit \
        --master spark://spark-master:7077 \
        --driver-memory 2g \
        --executor-memory 2g \
        --executor-cores 2 \
        --files /app/data/data/housing_dataset.csv \
        /app/data/scripts/housing_ml.py \
        --input /app/data/data/housing_dataset.csv \
        --output /app/data/results/housing_ml_output \
        --master spark://spark-master:7077
"
```

## Script Options

```
--input INPUT         Input CSV file path (required)
--output OUTPUT       Output directory for results (optional)
--master MASTER       Spark master URL (optional)
--local               Run in local mode
--container           Run in container mode
```

## Output

The script generates comprehensive outputs for both models:

1. **Console Output**:
   - Data exploration results
   - Filtering results
   - GroupBy and aggregation results
   - Feature selection results
   - Feature engineering details
   - Linear Regression model evaluation metrics
   - Random Forest model evaluation metrics
   - **Model comparison results with winner determination**

2. **Output Files** (if `--output` is specified):
   
   **Linear Regression Outputs:**
   - `model/`: Saved Linear Regression model
   - `linear_regression_metrics.txt`: Training and test metrics
   - `evaluation_summary.txt`: Detailed evaluation summary
   - `predictions_csv/`: Predictions in CSV format
   - `predictions/`: Predictions in Parquet format
   
   **Random Forest Outputs:**
   - `random_forest_model/`: Saved Random Forest model
   - `random_forest_metrics.txt`: Training and test metrics
   - `random_forest_evaluation_summary.txt`: Detailed evaluation summary
   - `random_forest_predictions_csv/`: Predictions in CSV format
   - `random_forest_predictions/`: Predictions in Parquet format
   
   **Comparison Outputs:**
   - `model_comparison.txt`: Comprehensive comparison report
   - `model_comparison.json`: Machine-readable comparison data
   - `selected_features.txt`: List of selected features
   - `status.txt`: Execution status log

## Output Structure

```
results/housing_ml_output/
├── model/                          # Linear Regression model
├── random_forest_model/            # Random Forest model
├── linear_regression_metrics.txt   # LR metrics
├── random_forest_metrics.txt       # RF metrics
├── evaluation_summary.txt          # LR evaluation summary
├── random_forest_evaluation_summary.txt  # RF evaluation summary
├── model_comparison.txt            # Comprehensive comparison
├── model_comparison.json           # JSON comparison data
├── selected_features.txt           # Feature list
├── predictions_csv/                 # LR predictions (CSV)
├── predictions/                    # LR predictions (Parquet)
├── random_forest_predictions_csv/  # RF predictions (CSV)
├── random_forest_predictions/      # RF predictions (Parquet)
└── status.txt                      # Execution log
```

## Model Evaluation

The script evaluates both models using multiple metrics:
- **RMSE** (Root Mean Squared Error): Lower is better
- **R²** (R-squared): Higher is better (0-1, measures variance explained)
- **MAE** (Mean Absolute Error): Lower is better

### Example Output:

**Linear Regression:**
```
Training RMSE: $150,000
Test RMSE: $160,000
Training R²: 0.75
Test R²: 0.73
Training MAE: $120,000
Test MAE: $130,000
```

**Random Forest:**
```
Training RMSE: $140,000
Test RMSE: $150,000
Training R²: 0.78
Test R²: 0.76
Training MAE: $110,000
Test MAE: $120,000
```

**Comparison:**
```
🏆 Overall Winner: Random Forest
   Score: Linear Regression: 0, Random Forest: 3
   Improvement: 6.25% better RMSE, 4.11% better R²
```

## Feature Selection

The script performs feature selection using:
1. **Correlation Analysis**: Calculates correlation between each feature and the target variable
2. **Threshold Filtering**: Selects features with absolute correlation >= 0.1
3. **Top Features**: Identifies top 10 features by correlation

## Filtering Examples

1. Properties with price between $500,000 and $1,000,000
2. Properties built after 2000
3. Properties with waterfront
4. Properties with 3+ bedrooms and 2+ bathrooms
5. Properties in specific cities (Seattle, Bellevue, Redmond)

## Aggregation Examples

1. Average price by city
2. Average price by neighborhood
3. Statistics by number of bedrooms
4. Statistics by condition and grade
5. Statistics by waterfront and view
6. Year built analysis (by decade)

## Troubleshooting

### Local Execution Issues
- Ensure PySpark is installed: `pip install pyspark`
- Check Python version: `python3 --version`
- Verify dataset exists: `ls -la data/housing_dataset.csv`

### Docker Container Issues
- Check if containers are running: `docker ps`
- Start containers: `docker-compose up -d`
- Check container logs: `docker logs spark-master`
- Install numpy in containers (if needed):
  ```bash
  docker exec spark-master apk add --no-cache py3-numpy
  docker exec spark-worker-1 apk add --no-cache py3-numpy
  docker exec spark-worker-2 apk add --no-cache py3-numpy
  ```

### Memory Issues
- Increase driver memory: `--driver-memory 4g`
- Increase executor memory: `--executor-memory 4g`
- Adjust shuffle partitions: `--conf spark.sql.shuffle.partitions=200`

## Performance

- **Local Mode**: Suitable for development and testing
- **Docker Mode**: Distributed execution with multiple workers
- **Dataset Size**: ~50,000 records
- **Execution Time**: ~2-5 minutes (depending on resources)

## Model Comparison

The script automatically compares both models and determines the winner based on:
- Test RMSE (lower is better)
- Test R² (higher is better)
- Test MAE (lower is better)

The comparison report includes:
- Side-by-side metric comparison
- Percentage improvements
- Overall winner determination
- Detailed recommendations

## Feature Engineering

The script automatically creates derived features to improve model accuracy:
1. **price_per_sqft**: Price divided by living area (indicates value density)
2. **total_rooms**: Sum of bedrooms and bathrooms (total room count)
3. **living_area_ratio**: Ratio of above-ground to total living area
4. **property_age**: Age of property (reference year - year built)
5. **grade_per_sqft**: Grade rating per square foot

These engineered features help capture non-linear relationships and improve model performance.

## Next Steps

1. ✅ Experiment with different models (Random Forest, GBT) - **COMPLETED**
2. ✅ Add feature engineering - **COMPLETED**
3. Add hyperparameter tuning with CrossValidator
4. Implement cross-validation for more robust evaluation
5. Add ensemble methods (combining both models)
6. Create visualization plots for model comparison
7. Add feature importance visualization

## References

- [Spark MLlib Documentation](https://spark.apache.org/docs/latest/ml-guide.html)
- [Linear Regression Guide](https://spark.apache.org/docs/latest/ml-classification-regression.html#linear-regression)
- [Random Forest Guide](https://spark.apache.org/docs/latest/ml-classification-regression.html#random-forest-regression)
- [Feature Selection](https://spark.apache.org/docs/latest/ml-features.html)
- [Model Evaluation](https://spark.apache.org/docs/latest/ml-evaluation.html)

## License

This project is for educational purposes.

