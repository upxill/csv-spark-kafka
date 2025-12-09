"""CSV reader utilities for the project."""
from pyspark.sql import SparkSession
from pyspark.sql.dataframe import DataFrame
from config.config import get_input_path


def read_csv(spark: SparkSession, path: str = None) -> DataFrame:
  
    if path is None:
        path = get_input_path()
    return spark.read.csv(path, header=True, inferSchema=True)
