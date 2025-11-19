from pyspark.sql import SparkSession

def create_spark_session(app_name, mode="local"):
    """
    Create a SparkSession with the appropriate configuration based on mode.
    
    Args:
        app_name (str): Name of the Spark application
        mode (str): Either "local" or "distributed"
    
    Returns:
        SparkSession: Configured Spark session
    """
    if mode == "local":
        # Local mode configuration
        builder = SparkSession.builder \
            .appName(app_name) \
            .master("local[*]") \
            .config("spark.driver.memory", "2g") \
            .config("spark.executor.memory", "2g") \
            .config("spark.sql.shuffle.partitions", "8") \
            .config("spark.default.parallelism", "8")
    
    else:  # distributed mode
        # Distributed mode configuration
        builder = SparkSession.builder \
            .appName(app_name) \
            .master("spark://spark-master:7077") \
            .config("spark.hadoop.fs.defaultFS", "hdfs://namenode:9000") \
            .config("spark.driver.memory", "4g") \
            .config("spark.executor.memory", "4g") \
            .config("spark.executor.cores", "2") \
            .config("spark.executor.instances", "2") \
            .config("spark.sql.shuffle.partitions", "100") \
            .config("spark.default.parallelism", "100")
    
    # Common configurations for both modes
    builder = builder.config("spark.sql.execution.arrow.pyspark.enabled", "true") \
        .config("spark.sql.adaptive.enabled", "true")
    
    return builder.getOrCreate()

def stop_spark_session(spark):
    """
    Safely stop the SparkSession.
    
    Args:
        spark: SparkSession to stop
    """
    if spark is not None:
        spark.stop()