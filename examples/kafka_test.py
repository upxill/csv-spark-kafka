"""Example of testing Kafka output (requires Kafka broker running)."""

import sys
sys.path.insert(0, '/Users/polagani/Documents/01-apache-spark')

from config.spark_config import create_spark_session
from config.config import get_input_path, get_kafka_brokers, get_kafka_topic
from src.reader import read_csv
from src.validator import validate_dataframe, validated_to_dicts
from src.transformer import transform_records
from src.kafka_writer import write_records_kafka


def test_kafka_output():
    """Test writing to Kafka (requires running Kafka broker)."""
    spark = create_spark_session("KafkaTest")
    
    # Read and validate
    df = read_csv(spark)
    validated_models, raw_dicts = validate_dataframe(df)
    validated_dicts = validated_to_dicts(validated_models)
    transformed = transform_records(validated_dicts)
    
    # Write to Kafka
    brokers = get_kafka_brokers()
    topic = get_kafka_topic()
    
    print(f"Attempting to write {len(transformed)} records to Kafka...")
    print(f"Brokers: {brokers}")
    print(f"Topic: {topic}")
    
    try:
        write_records_kafka(transformed, brokers=brokers, topic=topic)
        print("✓ Successfully wrote records to Kafka")
    except Exception as e:
        print(f"✗ Failed to write to Kafka: {e}")
        print("\nTo test with Kafka, ensure you have:")
        print("1. Kafka broker running on localhost:9092")
        print("2. Topic 'validated-records' created (or auto-create enabled)")
        print("\nOr specify custom brokers and topic:")
        print("  KAFKA_BROKERS='broker1:9092,broker2:9092' KAFKA_TOPIC='my-topic' python examples/kafka_test.py")


if __name__ == "__main__":
    test_kafka_output()
