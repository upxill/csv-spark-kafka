# Spark CSV-to-Kafka Data Pipeline

A modular Apache Spark ETL pipeline: read a CSV into a Spark DataFrame, validate every record against a Pydantic schema, normalize fields, write the results back out to CSV, and optionally publish the validated records to a Kafka topic. It's backed by a 52-test pytest suite covering config, schema, transformation, writer, and end-to-end behavior — built as a clean, tested example of data-engineering discipline rather than a one-off script.

## How this differs from my other RAG/data repos

This is the only repo in the cluster with no LLM, RAG, or agent component — it's a plain Spark + Pydantic + Kafka data pipeline, the kind of thing that could sit upstream of a RAG system as a data-prep or ingestion step. `genai-langchain`, `hybrid-rag-agent`, and `apachespark-rag-agent` are all LangChain/LangGraph retrieval agents; `cockroachdb-agent` is a CockroachDB-backed conversational agent. This repo is also the most heavily tested of the five — the others have none.

## Tech Stack

- Python 3.13, Apache Spark 4.0.1 (PySpark)
- Pydantic (schema validation)
- `kafka-python` (optional Kafka output)
- pandas, pyarrow
- pytest, pytest-mock (52 tests)

## Architecture

```
CSV file → Spark read → Pydantic validation → transform → write CSV
                                                        └─▶ (optional) publish to Kafka
```

- **`config/spark_config.py`** — builds the `SparkSession` with adaptive query execution enabled.
- **`config/config.py`** — resolves input/output paths and Kafka settings (`ENABLE_KAFKA`, `KAFKA_BROKERS`, `KAFKA_TOPIC`) from environment variables, with sane defaults.
- **`config/schema.py`** — `PersonSchema` (Pydantic): `name`, `age` (0–100), `job`, all whitespace-stripped; `validate_record`/`validate_records` helpers.
- **`src/reader.py`** — `read_csv()` loads the input file into a Spark DataFrame (header + inferred schema).
- **`src/validator.py`** — collects the DataFrame to Python dicts and validates each row against `PersonSchema`, logging and dropping invalid rows rather than failing the whole batch.
- **`src/transformer.py`** — title-cases `name`/`job`, leaves other fields untouched, and returns new dicts without mutating the input.
- **`src/writer.py`** — rebuilds a Spark DataFrame from the transformed records and writes a single coalesced CSV file to the output directory.
- **`src/kafka_writer.py`** — publishes the same records as JSON messages to a Kafka topic via `kafka-python`, with `acks=all`, retries, and per-record error handling.
- **`src/application.py`** — orchestrates read → validate → transform → write, then publishes to Kafka if `ENABLE_KAFKA=true`.

## Getting Started

### Prerequisites

- Python 3.13+
- Java (required by Spark)
- A local Kafka broker if you want to exercise the Kafka output (optional)

### Install & Run

```bash
python3 -m venv apache-spark
source apache-spark/bin/activate
pip install -r requirements.txt
python ./src/application.py
```

By default this reads `data/data.csv` and writes to `data/out/`. Override via environment variables:

```bash
INPUT_CSV_PATH=custom/input.csv OUTPUT_DIR=custom/output python ./src/application.py

# with Kafka output enabled
ENABLE_KAFKA=true KAFKA_BROKERS=localhost:9092 KAFKA_TOPIC=validated-records python ./src/application.py
```

### Tests

```bash
pytest tests/ -v
# or with coverage
pytest tests/ -v --cov=src --cov=config --cov-report=html
```

See `TESTING.md` for the full breakdown (config, schema, transformer, validator, writer, and integration tests).

## Project Structure

```
config/            spark_config.py, config.py, schema.py
src/
  application.py    pipeline entrypoint
  reader.py          CSV → DataFrame
  validator.py        Pydantic validation, invalid rows dropped
  transformer.py       field normalization
  writer.py             CSV output
  kafka_writer.py        optional Kafka publish
examples/kafka_test.py  standalone script for exercising Kafka output
tests/                    6 test files, 52 tests total
data/                      data.csv (sample input), out/, custom_out/
requirements.txt
TESTING.md
```

## Known Rough Edges

Being upfront about a few things worth cleaning up before this goes in front of a recruiter — see `meta.json` for the full list, but the main one: several modules hardcode `sys.path.insert(0, '/Users/polagani/Documents/01-apache-spark')`, a personal machine path, which will break for anyone else cloning the repo. Swap that for relative imports or install the project as a package (`pip install -e .`) before pointing people at it.
