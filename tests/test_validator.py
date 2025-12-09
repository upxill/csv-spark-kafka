"""Unit tests for validator module."""
import sys
sys.path.insert(0, '/Users/polagani/Documents/01-apache-spark')

from config.spark_config import create_spark_session
from src.validator import validate_dataframe, validated_to_dicts


class TestValidateDataFrame:
    """Test DataFrame validation."""

    @staticmethod
    def create_spark_session():
        """Helper to create Spark session."""
        return create_spark_session("TestValidator")

    def test_validate_dataframe_valid_records(self):
        """Test validating a DataFrame with valid records."""
        spark = self.create_spark_session()
        
        # Create a simple DataFrame
        data = [
            ("John", 30, "Developer"),
            ("Jane", 28, "Designer"),
            ("Bob", 35, "Manager"),
        ]
        df = spark.createDataFrame(data, ["name", "age", "job"])
        
        validated_models, raw_dicts = validate_dataframe(df)
        
        assert len(validated_models) == 3
        assert len(raw_dicts) == 3

    def test_validate_dataframe_returns_tuples(self):
        """Test that validate_dataframe returns both models and dicts."""
        spark = self.create_spark_session()
        
        data = [("John", 30, "Developer")]
        df = spark.createDataFrame(data, ["name", "age", "job"])
        
        result = validate_dataframe(df)
        
        assert isinstance(result, tuple)
        assert len(result) == 2
        validated_models, raw_dicts = result
        assert len(validated_models) == 1
        assert len(raw_dicts) == 1


class TestValidatedToDicts:
    """Test converting Pydantic models to dicts."""

    def test_validated_to_dicts(self):
        """Test converting validated models to dicts."""
        spark = self.create_spark_session()
        
        data = [
            ("John", 30, "Developer"),
            ("Jane", 28, "Designer"),
        ]
        df = spark.createDataFrame(data, ["name", "age", "job"])
        
        validated_models, _ = validate_dataframe(df)
        dicts = validated_to_dicts(validated_models)
        
        assert len(dicts) == 2
        assert all(isinstance(d, dict) for d in dicts)
        assert "name" in dicts[0]
        assert "age" in dicts[0]
        assert "job" in dicts[0]

    def test_validated_to_dicts_preserves_data(self):
        """Test that converting to dicts preserves data."""
        spark = self.create_spark_session()
        
        data = [("John", 30, "Developer")]
        df = spark.createDataFrame(data, ["name", "age", "job"])
        
        validated_models, _ = validate_dataframe(df)
        dicts = validated_to_dicts(validated_models)
        
        assert dicts[0]["name"] == "John"
        assert dicts[0]["age"] == 30
        assert dicts[0]["job"] == "Developer"

    @staticmethod
    def create_spark_session():
        """Helper to create Spark session."""
        return create_spark_session("TestValidatedToDicts")
