"""Unit tests for transformer module."""
import sys
sys.path.insert(0, '/Users/polagani/Documents/01-apache-spark')

from src.transformer import normalize_job, normalize_name, transform_records


class TestNormalizeFunctions:
    """Test normalization helper functions."""

    def test_normalize_name_basic(self):
        """Test basic name normalization."""
        assert normalize_name("john doe") == "John Doe"
        assert normalize_name("ALICE") == "Alice"
        assert normalize_name("bob") == "Bob"

    def test_normalize_name_with_whitespace(self):
        """Test name normalization with whitespace."""
        assert normalize_name("  john  ") == "John"
        assert normalize_name("\talice\n") == "Alice"

    def test_normalize_name_none(self):
        """Test that None is handled."""
        assert normalize_name(None) is None

    def test_normalize_job_basic(self):
        """Test basic job normalization."""
        assert normalize_job("developer") == "Developer"
        assert normalize_job("SOFTWARE ENGINEER") == "Software Engineer"
        assert normalize_job("manager") == "Manager"

    def test_normalize_job_with_whitespace(self):
        """Test job normalization with whitespace."""
        assert normalize_job("  developer  ") == "Developer"
        assert normalize_job("\tdesigner\n") == "Designer"

    def test_normalize_job_none(self):
        """Test that None is handled."""
        assert normalize_job(None) is None


class TestTransformRecords:
    """Test transform_records function."""

    def test_transform_valid_records(self):
        """Test transforming valid records."""
        records = [
            {"name": "john smith", "age": 30, "job": "developer"},
            {"name": "  alice johnson  ", "age": 28, "job": "  designer  "},
        ]
        result = transform_records(records)
        
        assert len(result) == 2
        assert result[0]["name"] == "John Smith"
        assert result[0]["job"] == "Developer"
        assert result[1]["name"] == "Alice Johnson"
        assert result[1]["job"] == "Designer"

    def test_transform_preserves_age(self):
        """Test that age is preserved during transformation."""
        records = [{"name": "john", "age": 30, "job": "developer"}]
        result = transform_records(records)
        assert result[0]["age"] == 30

    def test_transform_empty_list(self):
        """Test transforming an empty list."""
        result = transform_records([])
        assert result == []

    def test_transform_does_not_modify_original(self):
        """Test that original records are not modified."""
        records = [{"name": "john", "age": 30, "job": "developer"}]
        original_name = records[0]["name"]
        
        transform_records(records)
        
        # Original should not be modified
        assert records[0]["name"] == original_name

    def test_transform_with_none_values(self):
        """Test transforming records with None values."""
        records = [
            {"name": None, "age": 30, "job": None},
            {"name": "john", "age": 25, "job": "developer"},
        ]
        result = transform_records(records)
        
        assert result[0]["name"] is None
        assert result[0]["job"] is None
        assert result[1]["name"] == "John"
        assert result[1]["job"] == "Developer"
