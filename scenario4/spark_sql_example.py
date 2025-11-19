from pyspark.sql import SparkSession

# Initialize SparkSession
spark = SparkSession.builder \
    .appName("Spark SQL Example") \
    .getOrCreate()

# Create a DataFrame with sample data
data = [
    ("Alice", 34),
    ("Bob", 45),
    ("Cathy", 29),
    ("David", 40)
]

columns = ["Name", "Age"]

# Create DataFrame
df = spark.createDataFrame(data, columns)

print("✅ Original DataFrame:")
df.show()

# Register the DataFrame as a temporary SQL 
# table
df.createOrReplaceTempView("people")

# Use Spark SQL to select people with age greater than 30
result = spark.sql("SELECT Name, Age FROM people WHERE Age > 30")

print("✅ People with age greater than 30:")
result.show()

# Stop Spark session
spark.stop()
