"""Validation utilities that wrap Pydantic schema validation."""
from typing import List, Tuple
from pyspark.sql.dataframe import DataFrame
from config.schema import validate_records, PersonSchema


def validate_dataframe(df: DataFrame) -> Tuple[List[PersonSchema], List[dict]]:
    """Validate records in a DataFrame.

    Args:
        df: Spark DataFrame

    Returns:
        A tuple of (validated_models, raw_dicts)
    """
    records = df.collect()
    records_dict = [row.asDict() for row in records]

    validated = validate_records(records_dict)
    return validated, records_dict


def validated_to_dicts(validated_models: List[PersonSchema]) -> List[dict]:
    """Convert Pydantic models to plain dicts (model_dump for pydantic v2).

    Args:
        validated_models: list of PersonSchema

    Returns:
        list of dicts
    """
    return [m.model_dump() for m in validated_models]
