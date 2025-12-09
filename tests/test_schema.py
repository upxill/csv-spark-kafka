"""Unit tests for schema validation."""
import pytest
from pydantic import ValidationError

import sys
sys.path.insert(0, '/Users/polagani/Documents/01-apache-spark')

from config.schema import PersonSchema, validate_record, validate_records


class TestPersonSchema:
    """Test PersonSchema validation."""

    def test_valid_person(self):
        """Test creating a valid person record."""
        person = PersonSchema(name="John Doe", age=30, job="Engineer")
        assert person.name == "John Doe"
        assert person.age == 30
        assert person.job == "Engineer"

    def test_whitespace_stripping(self):
        """Test that whitespace is automatically stripped."""
        person = PersonSchema(name="  Alice  ", age=25, job="  Designer  ")
        assert person.name == "Alice"
        assert person.job == "Designer"

    def test_invalid_age_too_low(self):
        """Test that age below 0 is rejected."""
        with pytest.raises(ValidationError):
            PersonSchema(name="Bob", age=-1, job="Developer")

    def test_invalid_age_too_high(self):
        """Test that age above 100 is rejected."""
        with pytest.raises(ValidationError):
            PersonSchema(name="Carol", age=101, job="Manager")

    def test_empty_name(self):
        """Test that empty name is rejected."""
        with pytest.raises(ValidationError):
            PersonSchema(name="", age=30, job="Developer")

    def test_empty_job(self):
        """Test that empty job is rejected."""
        with pytest.raises(ValidationError):
            PersonSchema(name="Dave", age=30, job="")

    def test_missing_name(self):
        """Test that missing name field raises error."""
        with pytest.raises(ValidationError):
            PersonSchema(age=30, job="Developer")

    def test_missing_age(self):
        """Test that missing age field raises error."""
        with pytest.raises(ValidationError):
            PersonSchema(name="Eve", job="Developer")

    def test_missing_job(self):
        """Test that missing job field raises error."""
        with pytest.raises(ValidationError):
            PersonSchema(name="Frank", age=30)

    def test_boundary_age_zero(self):
        """Test that age 0 is valid."""
        person = PersonSchema(name="Infant", age=0, job="Baby")
        assert person.age == 0

    def test_boundary_age_hundred(self):
        """Test that age 100 is valid."""
        person = PersonSchema(name="Centenarian", age=100, job="Retired")
        assert person.age == 100


class TestValidateRecord:
    """Test validate_record function."""

    def test_validate_single_valid_record(self):
        """Test validating a single valid record."""
        record = {"name": "John", "age": 30, "job": "Developer"}
        result = validate_record(record)
        assert isinstance(result, PersonSchema)
        assert result.name == "John"

    def test_validate_single_invalid_record(self):
        """Test validating a single invalid record raises error."""
        record = {"name": "John", "age": 150, "job": "Developer"}
        with pytest.raises(ValidationError):
            validate_record(record)


class TestValidateRecords:
    """Test validate_records function."""

    def test_validate_multiple_valid_records(self):
        """Test validating multiple valid records."""
        records = [
            {"name": "John", "age": 30, "job": "Developer"},
            {"name": "Jane", "age": 28, "job": "Designer"},
            {"name": "Bob", "age": 35, "job": "Manager"},
        ]
        results = validate_records(records)
        assert len(results) == 3
        assert all(isinstance(r, PersonSchema) for r in results)

    def test_validate_mixed_records(self, capsys):
        """Test validating records with some invalid ones."""
        records = [
            {"name": "John", "age": 30, "job": "Developer"},
            {"name": "Jane", "age": 150, "job": "Designer"},  # Invalid age
            {"name": "Bob", "age": 35, "job": "Manager"},
        ]
        results = validate_records(records)
        # Should return only valid records
        assert len(results) == 2
        captured = capsys.readouterr()
        assert "Validation error" in captured.out

    def test_validate_empty_list(self):
        """Test validating an empty list."""
        results = validate_records([])
        assert results == []

    def test_validate_all_invalid_records(self, capsys):
        """Test validating records that are all invalid."""
        records = [
            {"name": "", "age": 30, "job": "Developer"},
            {"name": "Jane", "age": 150, "job": "Designer"},
        ]
        results = validate_records(records)
        assert len(results) == 0
        captured = capsys.readouterr()
        assert "Validation error" in captured.out
