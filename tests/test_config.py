"""Unit tests for config module."""
import os
import sys
sys.path.insert(0, '/Users/polagani/Documents/01-apache-spark')

from config.config import (
    get_input_path,
    get_output_path,
    get_kafka_enabled,
    get_kafka_brokers,
    get_kafka_topic,
)


class TestConfigFunctions:
    """Test configuration functions."""

    def test_get_input_path_default(self):
        """Test default input path."""
        # Ensure env var is not set
        if "INPUT_CSV_PATH" in os.environ:
            del os.environ["INPUT_CSV_PATH"]
        
        assert get_input_path() == "data/data.csv"

    def test_get_input_path_custom(self, monkeypatch):
        """Test custom input path via environment variable."""
        monkeypatch.setenv("INPUT_CSV_PATH", "custom/path.csv")
        assert get_input_path() == "custom/path.csv"

    def test_get_output_path_default(self):
        """Test default output path."""
        if "OUTPUT_DIR" in os.environ:
            del os.environ["OUTPUT_DIR"]
        
        assert get_output_path() == "data/out"

    def test_get_output_path_custom(self, monkeypatch):
        """Test custom output path via environment variable."""
        monkeypatch.setenv("OUTPUT_DIR", "custom/output")
        assert get_output_path() == "custom/output"

    def test_get_kafka_enabled_default(self):
        """Test Kafka disabled by default."""
        if "ENABLE_KAFKA" in os.environ:
            del os.environ["ENABLE_KAFKA"]
        
        assert get_kafka_enabled() is False

    def test_get_kafka_enabled_true(self, monkeypatch):
        """Test Kafka enabled via environment variable."""
        monkeypatch.setenv("ENABLE_KAFKA", "true")
        assert get_kafka_enabled() is True

    def test_get_kafka_enabled_false(self, monkeypatch):
        """Test Kafka explicitly disabled."""
        monkeypatch.setenv("ENABLE_KAFKA", "false")
        assert get_kafka_enabled() is False

    def test_get_kafka_enabled_case_insensitive(self, monkeypatch):
        """Test case-insensitive Kafka enabled check."""
        monkeypatch.setenv("ENABLE_KAFKA", "TRUE")
        assert get_kafka_enabled() is True
        
        monkeypatch.setenv("ENABLE_KAFKA", "True")
        assert get_kafka_enabled() is True

    def test_get_kafka_brokers_default(self):
        """Test default Kafka brokers."""
        if "KAFKA_BROKERS" in os.environ:
            del os.environ["KAFKA_BROKERS"]
        
        assert get_kafka_brokers() == "localhost:9092"

    def test_get_kafka_brokers_custom(self, monkeypatch):
        """Test custom Kafka brokers."""
        monkeypatch.setenv("KAFKA_BROKERS", "broker1:9092,broker2:9092")
        assert get_kafka_brokers() == "broker1:9092,broker2:9092"

    def test_get_kafka_topic_default(self):
        """Test default Kafka topic."""
        if "KAFKA_TOPIC" in os.environ:
            del os.environ["KAFKA_TOPIC"]
        
        assert get_kafka_topic() == "validated-records"

    def test_get_kafka_topic_custom(self, monkeypatch):
        """Test custom Kafka topic."""
        monkeypatch.setenv("KAFKA_TOPIC", "my-custom-topic")
        assert get_kafka_topic() == "my-custom-topic"
