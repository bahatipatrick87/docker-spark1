# Results & Conclusions

## 1. Model Performance

### Metrics
- AUC-ROC Score
- Classification Accuracy
- Confusion Matrix Components:
  - True Positives (TP)
  - True Negatives (TN)
  - False Positives (FP)
  - False Negatives (FN)

### Output Formats
1. CSV Output (`predictions_csv/`)
   - features_str (comma-separated values)
   - label
   - prediction
   - probability_1

2. Parquet Output (`predictions_parquet/`)
   - features_array (preserved array type)
   - label
   - prediction
   - probability_1

3. Saved Model (`logistic_regression_model/`)
   - Complete model state
   - Ready for production deployment

## 2. Technical Achievements

### Distributed Processing
- Successfully implemented Spark standalone cluster
- Efficient data distribution to workers
- Parallel processing of ML pipeline

### Data Engineering
- Robust feature engineering
- Standardized numerical features
- Type-safe data handling
- Multi-format output support

### Production Readiness
- Containerized deployment
- Configurable paths
- Error handling
- Clear logging

## 3. Key Learnings

### Technical Skills
- PySpark ML implementation
- Distributed computing patterns
- Docker containerization
- Data type handling

### Best Practices
- Feature standardization
- Model evaluation
- Error handling
- Output validation

## 4. Future Improvements

### Model Enhancements
- Cross-validation
- Hyperparameter tuning
- Additional ML algorithms
- Feature selection

### System Improvements
- Automated deployment
- Performance monitoring
- Resource optimization
- Input validation

### Documentation
- API documentation
- Deployment guides
- Performance benchmarks
- Troubleshooting guides