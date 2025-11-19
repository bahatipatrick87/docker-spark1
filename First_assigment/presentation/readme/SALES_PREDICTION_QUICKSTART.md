# Sales Prediction - Quick Start Guide

## 🚀 Quick Start (5 Minutes)

### Step 1: Run Locally

```bash
python3 test_sales_prediction_local.py
```

### Step 2: Check Results

```bash
# View evaluation summary
cat results/sales_prediction_output/evaluation_summary.txt

# View predictions
cat results/sales_prediction_output/predictions_csv/part-*.csv
```

### Step 3: Run in Container (Optional)

```bash
# Start containers
docker-compose up -d

# Run test
./test_sales_prediction_container.sh
```

## 📊 Expected Results

- **R² Score**: ~0.95 (Excellent model fit)
- **RMSE**: ~421 (Low prediction error)
- **Predictions**: Saved in CSV and Parquet formats

## 📁 Output Files

- `results/sales_prediction_output/evaluation_summary.txt` - Complete evaluation report
- `results/sales_prediction_output/predictions_csv/` - Predictions in CSV
- `results/sales_prediction_output/linear_regression_model/` - Saved model

## 🎯 Key Features

✅ Linear Regression for revenue prediction  
✅ Distributed computing with Spark  
✅ Comprehensive data analysis  
✅ Feature engineering  
✅ Multiple evaluation metrics  
✅ Production-ready model  

## 📚 Documentation

- **Full README**: `SALES_PREDICTION_README.md`
- **Presentation**: `SALES_PREDICTION_PRESENTATION.md`

## 🆘 Troubleshooting

**Issue**: Module not found  
**Solution**: `pip install pyspark numpy pandas`

**Issue**: Containers not running  
**Solution**: `docker-compose up -d`

**Issue**: numpy missing in container  
**Solution**: Script auto-installs numpy

## ✨ That's It!

Your sales prediction model is ready to use! 🎉


