"""
Smoke test for the FraudStreamIQ Docker Compose stack.

Checks that Kafka, Redis and PostgreSQL are all reachable and working:
  1. Send a message to a Kafka topic and read it back.
  2. Set a Redis key and read it back.
  3. Connect to PostgreSQL and run SELECT 1.

Run with:
    python scripts/smoke_test.py

Requires: kafka-python, redis, psycopg2-binary
    pip install kafka-python redis psycopg2-binary
"""

import json
import os
import sys
from dotenv import load_dotenv

load_dotenv()

from kafka import KafkaProducer, KafkaConsumer
import redis
import psycopg2


def check_kafka():
    print("Checking Kafka...")
    producer = KafkaProducer(
        bootstrap_servers="localhost:9092",
        value_serializer=lambda v: json.dumps(v).encode("utf-8"),
    )
    topic = "smoke_test"
    producer.send(topic, {"message": "hello"})
    producer.flush()

    consumer = KafkaConsumer(
        topic,
        bootstrap_servers="localhost:9092",
        auto_offset_reset="earliest",
        consumer_timeout_ms=5000,
        value_deserializer=lambda v: json.loads(v.decode("utf-8")),
    )
    for msg in consumer:
        if msg.value.get("message") == "hello":
            print("  Kafka OK: message sent and read back.")
            return True
    print("  Kafka FAILED: message was not read back.")
    return False


def check_redis():
    print("Checking Redis...")
    r = redis.Redis(host="localhost", port=6379, db=0)
    r.set("smoke_test_key", "hello")
    value = r.get("smoke_test_key")
    if value == b"hello":
        print("  Redis OK: key set and read back.")
        return True
    print("  Redis FAILED: key was not read back correctly.")
    return False


def check_postgres():
    print("Checking PostgreSQL...")
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        user=os.environ.get("POSTGRES_USER", "fraud_admin"),
        password=os.environ.get("POSTGRES_PASSWORD", "change_me"),
        dbname=os.environ.get("POSTGRES_DB", "frauddb"),
    )
    cur = conn.cursor()
    cur.execute("SELECT 1;")
    result = cur.fetchone()
    cur.close()
    conn.close()
    if result == (1,):
        print("  PostgreSQL OK: connected and query returned 1.")
        return True
    print("  PostgreSQL FAILED: unexpected query result.")
    return False


if __name__ == "__main__":
    results = {
        "Kafka": check_kafka(),
        "Redis": check_redis(),
        "PostgreSQL": check_postgres(),
    }

    print("\nSummary:")
    for service, ok in results.items():
        print(f"  {service}: {'PASS' if ok else 'FAIL'}")

    if not all(results.values()):
        sys.exit(1)
