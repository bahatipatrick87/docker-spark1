# Housing MLlib Project - Quick Start Guide

## Quick Start

### 1. Local Execution (Requires PySpark installed)

```bash
# Run locally
python3 test_housing_ml_local.py
```

### 2. Docker Container Execution (Recommended)

```bash
# Start Spark cluster
docker-compose up -d

# Wait for containers to be ready (30-60 seconds)
sleep 60

# Run the script
./test_housing_ml_container.sh
```

## Project Structure

```
docker-spark/
├── scripts/
│   └── housing_ml.py           # Main MLlib script
├── data/
│   └── housing_dataset.csv     # Housing dataset (~50k records)
├── results/
│   └── housing_ml_output/      # Output directory
├── test_housing_ml_local.py    # Local test script
├── test_housing_ml_container.sh # Docker test script
└── HOUSING_ML_README.md        # Full documentation
```

## What the Script Does

1. **Loads Data**: Reads housing dataset from CSV
2. **Explores Data**: Shows dataset statistics and schema
3. **Filters Data**: Demonstrates various filtering operations
4. **Aggregates Data**: Groups and aggregates by city, neighborhood, etc.
5. **Selects Features**: Uses correlation analysis to select important features
6. **Trains Model**: Trains a Linear Regression model using MLlib
7. **Evaluates Model**: Calculates RMSE and R² metrics
8. **Generates Predictions**: Creates predictions and saves results

## Expected Output

The script will output:
- Dataset statistics
- Filtering results
- Aggregation results
- Feature selection results
- Model evaluation metrics (RMSE, R²)
- Predictions saved to output directory

## Troubleshooting

### If Docker containers fail to start:
```bash
# Check container status
docker ps -a

# Check logs
docker logs spark-master

# Restart containers
docker-compose down
docker-compose up -d
```

### If numpy is missing in containers:
```bash
docker exec spark-master apk add --no-cache py3-numpy
docker exec spark-worker-1 apk add --no-cache py3-numpy
docker exec spark-worker-2 apk add --no-cache py3-numpy
```

### If you get memory errors:
Increase memory in docker-compose.yml or use:
```bash
--driver-memory 4g --executor-memory 4g
```

## Key Features Demonstrated

✅ **Feature Selection**: Correlation-based feature selection  
✅ **Filtering**: Multiple filtering operations  
✅ **GroupBy**: Grouping by various attributes  
✅ **Aggregation**: Statistical aggregations  
✅ **Linear Regression**: MLlib Linear Regression model  
✅ **Model Evaluation**: RMSE and R² metrics  
✅ **Local & Docker**: Works in both environments  

## Next Steps

1. Review the output in `results/housing_ml_output/`
2. Check the evaluation summary
3. Experiment with different feature combinations
4. Try different models (Random Forest, GBT)
5. Add hyperparameter tuning

## Documentation

For detailed documentation, see:
- `HOUSING_ML_README.md` - Full documentation
- Script comments in `scripts/housing_ml.py`

