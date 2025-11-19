#!/usr/bin/env python3
from pyspark.sql import SparkSession

# Simple Spark SQL example
if __name__ == "__main__":
    spark = SparkSession.builder.appName("Spark SQL Example").getOrCreate()

    data = [
        ("Alice", 34),
        ("Bob", 45),
        ("Cathy", 29),
        ("David", 40)
    ]
    columns = ["Name", "Age"]

    df = spark.createDataFrame(data, schema=columns)
    print("=== DataFrame ===")
    df.show()

    # Register temporary view and run SQL
    df.createOrReplaceTempView("people")
    result = spark.sql("SELECT Name, Age FROM people WHERE Age > 30 ORDER BY Age DESC")
    print("=== Query: people with Age > 30 ===")
    result.show()

    spark.stop()
