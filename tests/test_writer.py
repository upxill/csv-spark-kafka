"""Unit tests for writer module."""
import os
import tempfile
import shutil
import sys
sys.path.insert(0, '/Users/polagani/Documents/01-apache-spark')

from config.spark_config import create_spark_session
from src.writer import ensure_dir, write_records_csv


class TestEnsureDir:
    """Test directory creation utility."""

    def test_ensure_dir_creates_directory(self):
        """Test that ensure_dir creates a directory."""
        with tempfile.TemporaryDirectory() as tmpdir:
            test_path = os.path.join(tmpdir, "test", "nested", "dir")
            ensure_dir(test_path)
            assert os.path.isdir(test_path)

    def test_ensure_dir_existing_directory(self):
        """Test that ensure_dir works with existing directories."""
        with tempfile.TemporaryDirectory() as tmpdir:
            # Should not raise error for existing directory
            ensure_dir(tmpdir)
            assert os.path.isdir(tmpdir)


class TestWriteRecordsCSV:
    """Test CSV writer functionality."""

    @staticmethod
    def create_spark_session():
        """Helper to create Spark session."""
        return create_spark_session("TestCSVWriter")

    def test_write_records_csv(self):
        """Test writing records to CSV."""
        spark = self.create_spark_session()
        
        with tempfile.TemporaryDirectory() as tmpdir:
            records = [
                {"name": "John", "age": 30, "job": "Developer"},
                {"name": "Jane", "age": 28, "job": "Designer"},
            ]
            
            write_records_csv(spark, records, out_dir=tmpdir)
            
            # Check that output directory contains CSV files
            files = os.listdir(tmpdir)
            csv_files = [f for f in files if f.endswith('.csv')]
            assert len(csv_files) > 0

    def test_write_records_csv_empty_list(self, capsys):
        """Test writing empty record list."""
        spark = self.create_spark_session()
        
        with tempfile.TemporaryDirectory() as tmpdir:
            write_records_csv(spark, [], out_dir=tmpdir)
            
            captured = capsys.readouterr()
            assert "No records to write" in captured.out

    def test_write_records_csv_creates_directory(self):
        """Test that write_records_csv creates output directory."""
        spark = self.create_spark_session()
        
        with tempfile.TemporaryDirectory() as tmpdir:
            output_path = os.path.join(tmpdir, "nested", "output")
            records = [{"name": "John", "age": 30, "job": "Developer"}]
            
            write_records_csv(spark, records, out_dir=output_path)
            
            # Directory should be created
            assert os.path.isdir(output_path)

    def test_write_records_csv_with_special_characters(self):
        """Test writing records with special characters."""
        spark = self.create_spark_session()
        
        with tempfile.TemporaryDirectory() as tmpdir:
            records = [
                {"name": "José García", "age": 30, "job": "Developer"},
                {"name": "François Müller", "age": 28, "job": "Designer"},
            ]
            
            # Should not raise error
            write_records_csv(spark, records, out_dir=tmpdir)
            
            files = os.listdir(tmpdir)
            csv_files = [f for f in files if f.endswith('.csv')]
            assert len(csv_files) > 0
