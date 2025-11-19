# Scenario 2: Output Files and Terminal Display

## ✅ Enhanced Features

The script now displays **detailed outputs in the terminal** and **saves all results to your local project**.

## 📊 Terminal Outputs

When you run the script, you'll see:

1. **Data Loading & Processing**
   - Schema information
   - Sample data rows
   - Filtered data counts

2. **Model Training**
   - Training/test split counts
   - Model coefficients and intercept

3. **Predictions Display**
   - All predictions with detailed breakdown:
     - Actual vs Predicted labels
     - Probability scores
     - Correct/Incorrect indicators

4. **Evaluation Metrics**
   - AUC (Area Under ROC Curve)
   - Accuracy
   - Precision
   - Recall
   - F1 Score
   - Confusion Matrix (TP, TN, FP, FN)

5. **Output File Locations**
   - Clear display of where files are saved

## 💾 Saved Files in Local Project

All outputs are saved to: `results/scenario2_output/`

### 1. **evaluation_summary.txt**
   - Complete evaluation report
   - Dataset information
   - Model details
   - All metrics
   - File locations

### 2. **logistic_regression_model/**
   - Saved MLlib model
   - Can be loaded later for predictions
   - Contains model metadata and parameters

### 3. **predictions_csv/**
   - Predictions in CSV format
   - Columns: label, prediction, probability
   - Easy to open in Excel or other tools

### 4. **predictions_parquet/**
   - Predictions in Parquet format
   - Efficient for large datasets
   - Preserves all data types

## 📍 File Locations

**Local Mode:**
```
results/scenario2_output/
├── evaluation_summary.txt
├── logistic_regression_model/
├── predictions_csv/
└── predictions_parquet/
```

**Container Mode:**
- Files are saved to `/app/data/results/scenario2_output/` inside container
- Accessible on host at `results/scenario2_output/` (via volume mount)

## 🚀 Usage Examples

### Local Execution
```bash
python3 test_scenario2_local.py
```

Outputs will be in: `results/scenario2_output/`

### Container Execution
```bash
./test_scenario2_container.sh
```

Outputs will be in: `results/scenario2_output/` (accessible on host)

## 📖 Reading the Outputs

### View Summary
```bash
cat results/scenario2_output/evaluation_summary.txt
```

### View Predictions CSV
```bash
cat results/scenario2_output/predictions_csv/part-*.csv
```

### Load Model (Python)
```python
from pyspark.ml.classification import LogisticRegressionModel

model = LogisticRegressionModel.load("results/scenario2_output/logistic_regression_model")
```

## ✨ What's New

1. ✅ **Enhanced Terminal Display**
   - Detailed prediction breakdown
   - Additional metrics (Precision, Recall, F1)
   - Clear file location display

2. ✅ **Evaluation Summary File**
   - Complete report saved as text file
   - Easy to share or archive

3. ✅ **Better Output Organization**
   - All files clearly labeled
   - Consistent structure
   - Easy to find results

4. ✅ **Works Both Locally and in Containers**
   - Automatic path resolution
   - Files always saved to accessible location

## 📝 Example Terminal Output

```
======================================================================
EVALUATION RESULTS
======================================================================
AUC (Area Under ROC Curve) = 1.0000
Accuracy = 0.7143 (71.43%)
Precision = 0.7500
Recall = 0.6667
F1 Score = 0.7059

Confusion Matrix:
  True Positives (TP)  = 2
  True Negatives (TN)  = 3
  False Positives (FP) = 1
  False Negatives (FN) = 1
======================================================================

======================================================================
OUTPUT FILES SAVED TO LOCAL PROJECT:
======================================================================
  Local project path: results/scenario2_output/
  - Model: logistic_regression_model/
  - Predictions CSV: predictions_csv/
  - Predictions Parquet: predictions_parquet/
  - Summary: evaluation_summary.txt
======================================================================
```

All outputs are now displayed in the terminal **AND** saved to your local project! 🎉

