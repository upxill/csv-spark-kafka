"""Spark configuration settings."""

from pyspark.sql import SparkSession


def create_spark_session(app_name: str = "MySparkApp") -> SparkSession:
    spark = SparkSession.builder \
        .appName(app_name) \
        .config("spark.sql.adaptive.enabled", "true") \
        .getOrCreate()
    
    return spark
