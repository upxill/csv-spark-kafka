"""Kafka writer utilities for publishing records to Kafka topics."""
import json
from typing import List, Dict
from kafka import KafkaProducer
from kafka.errors import KafkaError


def write_records_kafka(records: List[Dict], brokers: str = "localhost:9092", topic: str = "validated-records") -> None:
    """Write records to Kafka topic as JSON messages.

    Args:
        records: list of dicts to publish
        brokers: Kafka broker addresses (comma-separated)
        topic: Kafka topic name

    Returns:
        None
    """
    if not records:
        print("No records to write to Kafka.")
        return

    try:
        # Parse brokers string into list
        broker_list = [b.strip() for b in brokers.split(",")]
        
        producer = KafkaProducer(
            bootstrap_servers=broker_list,
            value_serializer=lambda v: json.dumps(v).encode("utf-8"),
            acks="all",
            retries=3,
        )
        
        success_count = 0
        error_count = 0
        
        for idx, record in enumerate(records):
            try:
                future = producer.send(topic, value=record)
                # Wait for the send to complete with a timeout
                future.get(timeout=10)
                success_count += 1
            except KafkaError as e:
                print(f"Error sending record {idx}: {e}")
                error_count += 1
        
        producer.flush()
        producer.close()
        
        print(f"Wrote {success_count} records to Kafka topic '{topic}' on {brokers}")
        if error_count > 0:
            print(f"Failed to write {error_count} records")
            
    except Exception as e:
        print(f"Error connecting to Kafka: {e}")
        raise
