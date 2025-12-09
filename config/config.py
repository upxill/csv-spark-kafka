"""Configuration loader for environment variables."""
import os


def get_input_path() -> str:
    """Get input CSV path from environment or use default."""
    return os.getenv("INPUT_CSV_PATH", "data/data.csv")


def get_output_path() -> str:
    """Get output directory from environment or use default."""
    return os.getenv("OUTPUT_DIR", "data/out")


def get_kafka_enabled() -> bool:
    """Check if Kafka output is enabled."""
    return os.getenv("ENABLE_KAFKA", "false").lower() == "true"


def get_kafka_brokers() -> str:
    """Get Kafka broker addresses from environment or use default."""
    return os.getenv("KAFKA_BROKERS", "localhost:9092")


def get_kafka_topic() -> str:
    """Get Kafka topic name from environment or use default."""
    return os.getenv("KAFKA_TOPIC", "validated-records")
