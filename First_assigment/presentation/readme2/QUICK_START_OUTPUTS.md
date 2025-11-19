# Quick Start: View Your Outputs

## ✅ Your Outputs Are Ready!

All outputs are successfully generated in: `results/housing_ml_output/`

### Quick View Commands:

```bash
# View evaluation summary
cat results/housing_ml_output/evaluation_summary.txt

# View metrics
cat results/housing_ml_output/metrics.txt

# View predictions (first 10 lines)
head -10 results/housing_ml_output/predictions_csv/*.csv

# View selected features
cat results/housing_ml_output/selected_features.txt

# View status log
cat results/housing_ml_output/status.txt

# List all outputs
ls -lh results/housing_ml_output/
```

### Output Files Summary:

1. **evaluation_summary.txt** - Complete model evaluation
   - Training RMSE: $57,524.82
   - Test RMSE: $60,379.84
   - Training R²: 0.8375
   - Test R²: 0.8234
   - Feature importance rankings

2. **predictions_csv/** - Predictions in CSV format (301 rows)
   - File: `part-00000-*.csv`
   - Columns: `label`, `prediction`

3. **predictions/** - Predictions in Parquet format
   - File: `part-00000-*.snappy.parquet`
   - More efficient for Spark

4. **model/** - Saved Linear Regression model
   - Can be loaded for future predictions

5. **selected_features.txt** - 8 selected features
6. **status.txt** - Complete execution log
7. **metrics.txt** - Quick metrics reference
8. **training_progress.txt** - Training/test set sizes

### Note:
The outputs are **NOT empty** - they contain:
- 301 prediction rows (including header)
- Complete model evaluation metrics
- Saved model files
- Status logs

If you're not seeing the files, check:
1. Are you in the correct directory? (`cd /Users/bahatipatrick/docker-spark`)
2. Are you looking in `results/housing_ml_output/`?
3. Remember that predictions are in subdirectories (`predictions_csv/`, `predictions/`)

