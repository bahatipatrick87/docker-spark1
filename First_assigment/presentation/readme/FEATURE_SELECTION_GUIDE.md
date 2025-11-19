# Feature Selection & Code Improvements Guide

## ✅ Improvements Made

The `sales_prediction.py` script has been enhanced with the following improvements:

---

## 🎯 1. Feature Selection

### What is Feature Selection?
Feature selection helps identify the most important features for predicting the target variable. This improves model performance and reduces overfitting.

### Implementation
- **Method**: Correlation Analysis
- **Process**: Calculates correlation between each numeric feature and the target variable (`predicted_revenue`)
- **Threshold**: Features with correlation >= 0.1 are selected
- **Benefits**: 
  - Reduces model complexity
  - Improves training speed
  - Focuses on relevant features

### How It Works
```python
# Calculate correlation for each feature
corr_value = data.select(corr(feature, "predicted_revenue"))

# Select features above threshold
selected_features = features with correlation >= 0.1
```

---

## 📊 2. Filter, GroupBy, and Aggregation Examples

### Filter Examples

**Example 1: Filter High Revenue Customers**
```python
high_revenue = data.filter(col("predicted_revenue") > 3000)
```

**Example 2: Filter Multiple Conditions**
```python
data = data.filter(col("predicted_revenue") > 0) \
           .filter(col("age") > 0) \
           .filter(col("annual_income") > 0)
```

**Example 3: Filter High Income Customers**
```python
high_income = data.filter(col("annual_income") > 50000)
```

### GroupBy Examples

**Example 1: Average Revenue by Product Category**
```python
revenue_by_category = data.groupBy("product_category").agg(
    avg("predicted_revenue").alias("avg_revenue"),
    count("customer_id").alias("customer_count"),
    sum("predicted_revenue").alias("total_revenue")
)
```

**Example 2: Revenue Statistics by Region**
```python
revenue_by_region = data.groupBy("region").agg(
    avg("predicted_revenue").alias("avg_revenue"),
    count("customer_id").alias("customer_count"),
    min("predicted_revenue").alias("min_revenue"),
    max("predicted_revenue").alias("max_revenue")
)
```

**Example 3: Combined Filter + GroupBy**
```python
high_income_by_region = data.filter(col("annual_income") > 50000) \
                            .groupBy("region").agg(
                                avg("predicted_revenue").alias("avg_revenue"),
                                count("customer_id").alias("customer_count")
                            )
```

### Aggregation Examples

**Example 1: Overall Statistics**
```python
revenue_stats = data.agg(
    mean("predicted_revenue").alias("mean_revenue"),
    stddev("predicted_revenue").alias("stddev_revenue"),
    min("predicted_revenue").alias("min_revenue"),
    max("predicted_revenue").alias("max_revenue"),
    sum("predicted_revenue").alias("total_revenue")
)
```

**Example 2: Mean Error Calculation**
```python
error_stats = predictions.agg(
    mean("error").alias("mean_error"),
    mean("percentage_error").alias("mean_percentage_error")
)
```

---

## 🔧 3. Code Simplification

### Improvements Made

1. **Clearer Function Names**: Functions have descriptive names
2. **Better Comments**: Each section is clearly commented
3. **Step-by-Step Process**: Main function follows clear steps (1-12)
4. **Simplified Logic**: Removed unnecessary complexity
5. **Better Error Handling**: More informative error messages
6. **Consistent Formatting**: Uniform code style throughout

### Code Structure

```
1. Load Data
2. Explore Data (with filter, groupby, aggregation examples)
3. Preprocess Data
4. Feature Selection (NEW!)
5. Create Features
6. Split Data
7. Train Model
8. Evaluate Model
9. Generate Predictions
10. Save Results
```

---

## 📝 4. Key Functions Explained

### `explore_data(spark, data)`
- Performs exploratory data analysis
- **Includes**: Filter, GroupBy, and Aggregation examples
- Shows data statistics and patterns

### `perform_feature_selection(spark, data, ...)`
- **NEW FUNCTION**: Performs feature selection
- Calculates correlations with target
- Selects features above threshold
- Returns selected features list

### `preprocess_data(data)`
- Cleans and prepares data
- Uses **FILTER** to remove invalid records
- Casts columns to proper types

### `create_features(data, selected_features)`
- Creates feature vectors
- Uses **selected features** from feature selection
- Encodes categorical variables

### `evaluate_model(model, test_data)`
- Evaluates model performance
- Uses **AGGREGATION** to calculate mean errors
- Returns comprehensive metrics

---

## 🚀 How to Use

### Run the Script

```bash
# Local execution
python3 scripts/sales_prediction.py \
    --input data/customer_sales_data.csv \
    --output results/sales_prediction_output \
    --local

# Container execution
./test_sales_prediction_container.sh
```

### Feature Selection Parameters

You can modify the correlation threshold in the code:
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

---

## 📊 Output Examples

### Feature Selection Output

```
FEATURE SELECTION - Correlation Analysis
================================================================================

[1] Analyzing 9 numeric features...
   Features: age, annual_income, spending_score, purchase_frequency, ...

[2] Calculating correlations with target variable...

[3] Feature Correlations with Target (sorted by absolute correlation):
+------------------+------------+----------------+
|feature           |correlation |correlation_raw |
+------------------+------------+----------------+
|purchase_frequency|0.85        |0.85            |
|avg_order_value   |0.72        |0.72            |
|spending_score    |0.65        |0.65            |
...

[4] Selected Features (correlation >= 0.1):
   Selected: 8 out of 9 features
   Features: purchase_frequency, avg_order_value, spending_score, ...
```

### Filter/GroupBy Output

```
[5] FILTER Example - Customers with revenue > $3000:
   Found 45 customers with revenue > $3000

[6] GROUPBY Example - Average revenue by product category:
+----------------+-----------+--------------+-------------+
|product_category|avg_revenue|customer_count|total_revenue|
+----------------+-----------+--------------+-------------+
|Electronics     |3500.25    |35            |122508.75    |
|Clothing        |2800.50    |40            |112020.00    |
...
```

---

## 🎓 Learning Points

### Filter
- **Purpose**: Select rows based on conditions
- **Syntax**: `data.filter(condition)`
- **Use Cases**: Data cleaning, subsetting data

### GroupBy
- **Purpose**: Group data by one or more columns
- **Syntax**: `data.groupBy("column").agg(...)`
- **Use Cases**: Aggregations by category, summary statistics

### Aggregation
- **Purpose**: Calculate summary statistics
- **Functions**: `mean()`, `sum()`, `count()`, `min()`, `max()`, `stddev()`
- **Use Cases**: Overall statistics, error calculations

### Feature Selection
- **Purpose**: Identify important features
- **Method**: Correlation analysis
- **Benefits**: Better model performance, faster training

---

## ✅ Benefits

1. **Feature Selection**: Automatically selects relevant features
2. **Better Understanding**: Clear examples of filter, groupby, aggregation
3. **Simpler Code**: Easier to read and understand
4. **Better Performance**: Selected features improve model efficiency
5. **Educational**: Great for learning Spark operations

---

## 📚 Additional Resources

- **PySpark Documentation**: https://spark.apache.org/docs/latest/api/python/
- **Filter Operations**: https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrame.filter.html
- **GroupBy Operations**: https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrame.groupBy.html
- **Aggregation Functions**: https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/functions.html

---

**Last Updated**: November 2024  
**Version**: 2.0  
**Status**: ✅ Enhanced with Feature Selection & Simplified Code

