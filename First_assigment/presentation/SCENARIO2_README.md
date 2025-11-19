# Scenario 2: Machine Learning with MLlib - Complete Guide

## Overview
This scenario implements a **Logistic Regression** model using PySpark MLlib to predict whether a customer will buy a product based on features like age, income, and gender.

## Files Created
- **`scripts/scenario2.py`** - Main MLlib implementation script
- **`data/customer_data.csv`** - Dataset with customer information
- **`test_scenario2_local.py`** - Test script for local execution
- **`test_scenario2_container.sh`** - Test script for container execution

## Dataset Format
The `customer_data.csv` file has the following format:
```
age,income,gender,label
25,50000,0,0
32,60000,1,1
47,120000,0,1
51,130000,1,0
30,55000,0,0
```

**Columns:**
- `age`: Customer age (integer)
- `income`: Customer income (integer)
- `gender`: Gender (0 or 1)
- `label`: Purchase outcome (0 = no purchase, 1 = purchase)

## Quick Start

### Option 1: Run Locally (Easiest)
```bash
python3 test_scenario2_local.py
```

Or run directly:
```bash
python3 scripts/scenario2.py \
    --input data/customer_data.csv \
    --output results/scenario2_output \
    --local
```

### Option 2: Run in Docker Container

**Step 1:** Start Docker containers
```bash
docker-compose up -d
```

**Step 2:** Wait for containers to be ready (check with `docker-compose ps`)

**Step 3:** Run the test script
```bash
./test_scenario2_container.sh
```

Or run manually:
```bash
docker exec -it spark-master bash -c "
    spark-submit \
        --master spark://spark-master:7077 \
        --files /app/data/data/customer_data.csv \
        /app/data/scripts/scenario2.py \
        --input /app/data/data/customer_data.csv \
        --output /app/data/results/scenario2_output \
        --container \
        --master spark://spark-master:7077
"
```

### Option 3: Using Jupyter Notebook
1. Access Jupyter at `http://localhost:8888`
2. Create a new notebook
3. Copy and run the code from `scenario2.py`

## Command-Line Arguments

| Argument | Required | Description | Example |
|----------|----------|-------------|---------|
| `--input` | Yes | Path to customer_data.csv | `data/customer_data.csv` |
| `--output` | No | Output directory for model and predictions | `results/scenario2_output` |
| `--master` | No | Spark master URL | `spark://spark-master:7077` |
| `--local` | No | Run in local mode | (flag) |
| `--container` | No | Running inside container | (flag) |

## Implementation Steps

The script follows these steps:

1. **Initialize Spark Session** - Creates SparkSession with appropriate master
2. **Load Data** - Reads CSV file with header and schema inference
3. **SELECT** - Keeps only required columns (age, income, gender, label)
4. **FILTER** - Removes nulls and enforces label values (0 or 1)
5. **GROUPBY** - Shows average income by label (example)
6. **Feature Assembly** - Assembles features into a single vector
7. **Train/Test Split** - Splits data 80/20 for training and testing
8. **Train Model** - Trains Logistic Regression model
9. **Make Predictions** - Predicts on test set
10. **Evaluate** - Calculates AUC, Accuracy, and Confusion Matrix
11. **Save Outputs** - Saves model, predictions (CSV and Parquet)
12. **Stop Spark** - Cleanly stops Spark session

## Output Files

When you specify `--output`, the script creates:

```
results/scenario2_output/
├── logistic_regression_model/     # Saved MLlib model
├── predictions_csv/               # Predictions in CSV format
│   └── part-00000-*.csv
└── predictions_parquet/           # Predictions in Parquet format
    └── part-00000-*.parquet
```

### Accessing Outputs

**Local Mode:**
- Outputs are saved directly to the specified path
- Example: `results/scenario2_output/`

**Container Mode:**
- Outputs are saved to `/app/data/results/scenario2_output/` inside container
- These are accessible on your host at `results/scenario2_output/` (due to volume mount)

## Example Output

```
======================================================================
EVALUATION RESULTS
======================================================================
AUC (Area Under ROC Curve) = 1.0000
Accuracy = 0.7143 (71.43%)
Confusion Matrix:
  True Positives (TP)  = 2
  True Negatives (TN)  = 3
  False Positives (FP) = 1
  False Negatives (FN) = 1
======================================================================
```

## Understanding the Results

### Model Coefficients
- **Coefficients**: Weights for each feature (age, income, gender)
- **Intercept**: Base value before feature contributions
- Positive coefficients increase purchase probability
- Negative coefficients decrease purchase probability

### Evaluation Metrics
- **AUC**: Area Under ROC Curve (0.5 = random, 1.0 = perfect)
- **Accuracy**: Overall percentage of correct predictions
- **Confusion Matrix**: 
  - TP: Correctly predicted purchases
  - TN: Correctly predicted no-purchases
  - FP: Incorrectly predicted purchases
  - FN: Missed purchases

### Predictions File
The CSV predictions file contains:
- `label`: Actual outcome (0 or 1)
- `prediction`: Predicted outcome (0.0 or 1.0)
- `probability`: Probability vector as string `[P(no purchase), P(purchase)]`

## Troubleshooting

### Issue: "CSV must contain columns: ..."
**Solution**: Ensure your CSV has columns: `age`, `income`, `gender`, `label`

### Issue: "No rows found"
**Solution**: Check that the file path is correct and the file exists

### Issue: Low accuracy with small dataset
**Solution**: 
- Add more training data (recommended: 100+ rows)
- The current dataset has only 5 rows, which is very small for ML

### Issue: Spark connection errors in container
**Solution**: 
- Ensure containers are running: `docker-compose ps`
- Check Spark master is accessible: `docker exec spark-master ping spark-master`
- Wait a few seconds after starting containers for services to initialize

### Issue: File not found in container
**Solution**: 
- Use absolute paths: `/app/data/data/customer_data.csv`
- Or use relative paths with `--container` flag
- Check volume mounts: `docker-compose.yml` should mount `./:/app/data`

## Adding More Data

To improve model performance, add more rows to `customer_data.csv`:

```bash
# Example: Add more data
cat >> data/customer_data.csv << EOF
28,45000,1,0
35,75000,0,1
42,95000,1,1
29,50000,0,0
38,85000,1,1
EOF
```

## Next Steps

1. **Improve the Model:**
   - Add more training data (100+ rows recommended)
   - Try different algorithms (Random Forest, Gradient Boosting)
   - Tune hyperparameters (maxIter, regParam)
   - Use cross-validation

2. **Feature Engineering:**
   - Normalize/scale features
   - Create interaction features
   - Handle missing values
   - Encode categorical variables

3. **Model Deployment:**
   - Save and load models for production
   - Create prediction API
   - Monitor model performance over time

## Additional Resources

- [PySpark MLlib Documentation](https://spark.apache.org/docs/latest/ml-guide.html)
- [Logistic Regression Guide](https://spark.apache.org/docs/latest/ml-classification-regression.html#logistic-regression)
- [Binary Classification Evaluator](https://spark.apache.org/docs/latest/ml-evaluation.html#binary-classification-evaluator)

## Summary

✅ **Local Execution**: `python3 test_scenario2_local.py`  
✅ **Container Execution**: `./test_scenario2_container.sh`  
✅ **Outputs Saved**: Model and predictions in `results/scenario2_output/`  
✅ **Works Both Ways**: Same script works locally and in containers!

