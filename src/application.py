"""Main application entry point."""

import sys
sys.path.insert(0, '/Users/polagani/Documents/01-apache-spark')

from config.spark_config import create_spark_session
from config.config import get_input_path, get_output_path, get_kafka_enabled, get_kafka_brokers, get_kafka_topic
from src.reader import read_csv
from src.validator import validate_dataframe, validated_to_dicts
from src.transformer import transform_records
from src.writer import write_records_csv
from src.kafka_writer import write_records_kafka


def main():
    spark = create_spark_session("MySparkApp")

    # Read CSV into DataFrame using dynamic path
    df = read_csv(spark)


    # Validate rows
    validated_models, raw_dicts = validate_dataframe(df)
    validated_dicts = validated_to_dicts(validated_models)

    print(f"\nTotal rows read: {len(raw_dicts)}")
    print(f"Validated rows: {len(validated_dicts)}")


    # Transform validated records
    transformed = transform_records(validated_dicts)

    # Write transformed records to CSV
    output_dir = get_output_path()
    write_records_csv(spark, transformed, out_dir=output_dir)

    # Optionally write to Kafka if enabled
    if get_kafka_enabled():
        kafka_brokers = get_kafka_brokers()
        kafka_topic = get_kafka_topic()
        print(f"\nPublishing to Kafka topic '{kafka_topic}' on {kafka_brokers}...")
        write_records_kafka(transformed, brokers=kafka_brokers, topic=kafka_topic)

    print("\nData preview from Spark source:")
    df.show()
    df.printSchema()



if __name__ == "__main__":
    main()
