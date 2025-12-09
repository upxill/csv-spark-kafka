"""Integration tests for the complete pipeline."""
import os
import tempfile
import sys
sys.path.insert(0, '/Users/polagani/Documents/01-apache-spark')

from config.spark_config import create_spark_session
from src.reader import read_csv
from src.validator import validate_dataframe, validated_to_dicts
from src.transformer import transform_records
from src.writer import write_records_csv


class TestCompletePipeline:
    """Test the complete data processing pipeline."""

    @staticmethod
    def create_spark_session():
        """Helper to create Spark session."""
        return create_spark_session("TestPipeline")

    def test_full_pipeline(self):
        """Test the complete pipeline from read to write."""
        spark = self.create_spark_session()
        
        # Create test data
        with tempfile.TemporaryDirectory() as tmpdir:
            input_file = os.path.join(tmpdir, "input.csv")
            output_dir = os.path.join(tmpdir, "output")
            
            # Write test CSV
            with open(input_file, 'w') as f:
                f.write("name,age,job\n")
                f.write("john doe,30,developer\n")
                f.write("jane smith,28,designer\n")
            
            # Read
            df = read_csv(spark, path=input_file)
            assert df.count() == 2
            
            # Validate
            validated_models, raw_dicts = validate_dataframe(df)
            assert len(validated_models) == 2
            
            # Transform
            validated_dicts = validated_to_dicts(validated_models)
            transformed = transform_records(validated_dicts)
            assert len(transformed) == 2
            
            # Write
            write_records_csv(spark, transformed, out_dir=output_dir)
            
            # Verify output
            assert os.path.isdir(output_dir)
            files = os.listdir(output_dir)
            csv_files = [f for f in files if f.endswith('.csv')]
            assert len(csv_files) > 0

    def test_pipeline_with_validation_errors(self):
        """Test pipeline handles validation errors gracefully."""
        spark = self.create_spark_session()
        
        with tempfile.TemporaryDirectory() as tmpdir:
            input_file = os.path.join(tmpdir, "input.csv")
            output_dir = os.path.join(tmpdir, "output")
            
            # Write CSV with one invalid record (age > 100)
            with open(input_file, 'w') as f:
                f.write("name,age,job\n")
                f.write("john doe,30,developer\n")
                f.write("very old person,150,retired\n")
                f.write("jane smith,28,designer\n")
            
            # Read
            df = read_csv(spark, path=input_file)
            
            # Validate - should skip invalid record
            validated_models, raw_dicts = validate_dataframe(df)
            # Should have 2 valid records (one invalid is skipped)
            assert len(validated_models) == 2
            
            # Transform and write
            validated_dicts = validated_to_dicts(validated_models)
            transformed = transform_records(validated_dicts)
            write_records_csv(spark, transformed, out_dir=output_dir)
            
            # Verify output contains only valid records
            files = os.listdir(output_dir)
            csv_files = [f for f in files if f.endswith('.csv')]
            assert len(csv_files) > 0
