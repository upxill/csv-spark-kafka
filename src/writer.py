"""Writer utilities to persist transformed records."""
import os
from typing import List, Dict
from pyspark.sql import SparkSession


def ensure_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def write_records_csv(spark: SparkSession, records: List[Dict], out_dir: str = "data/out", mode: str = "overwrite") -> None:
    """Write a list of dicts to CSV using Spark.

    Args:
        spark: SparkSession
        records: list of dicts
        out_dir: output directory
        mode: write mode
    """
    ensure_dir(out_dir)
    if not records:
        print("No records to write.")
        return

    # Create DataFrame from list of dicts
    df = spark.createDataFrame(records)
    # Coalesce to 1 file for convenience
    df.coalesce(1).write.mode(mode).option("header", "true").csv(out_dir)
    print(f"Wrote {len(records)} records to {out_dir}")
