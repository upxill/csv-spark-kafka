# Apache Spark Data Processing Pipeline

A modular Apache Spark application for reading, validating, transforming, and writing data with support for CSV and Kafka outputs.

## Features

- **Modular Architecture**: Separated concerns into reader, validator, transformer, and writer modules
- **Data Validation**: Pydantic-based schema validation with constraints
- **Dynamic Configuration**: Environment variable-based configuration for flexible deployments
- **Multiple Output Formats**: Write to CSV or Kafka topics
- **Error Handling**: Comprehensive error handling and validation reporting
- **Comprehensive Testing**: 52 unit and integration tests with 100% pass rate
- **Production-Ready**: Type hints, docstrings, and logging throughout

## Project Structure

```
├── src/                           # Application source code
│   ├── application.py             # Main entry point and orchestration
│   ├── reader.py                  # CSV reading module
│   ├── validator.py               # Data validation module
│   ├── transformer.py             # Data transformation module
│   ├── writer.py                  # CSV writer module
│   ├── kafka_writer.py            # Kafka writer module
│   └── __init__.py                # Package initialization
├── config/                        # Configuration modules
│   ├── spark_config.py            # Spark session configuration
│   ├── schema.py                  # Pydantic data schemas
│   ├── config.py                  # Environment-based configuration
│   └── __init__.py                # Package initialization
├── data/
│   ├── data.csv                   # Input data file
│   └── out/                       # Output directory for CSV files
├── examples/
│   └── kafka_test.py              # Example Kafka testing script
├── tests/                         # Unit and integration tests (52 tests)
│   ├── test_config.py             # Configuration tests (12)
│   ├── test_schema.py             # Schema validation tests (18)
│   ├── test_transformer.py        # Transformation tests (11)
│   ├── test_validator.py          # DataFrame validation tests (4)
│   ├── test_writer.py             # CSV writer tests (5)
│   ├── test_integration.py        # End-to-end pipeline tests (2)
│   ├── conftest.py                # Pytest configuration
│   └── __init__.py                # Package initialization
├── logs/                          # Application logs
├── notebooks/                     # Jupyter notebooks for exploration
├── requirements.txt               # Python dependencies
├── .gitignore                     # Git ignore rules
├── TESTING.md                     # Comprehensive testing guide
└── README.md                      # This file
```

## Requirements

- Python 3.13+
- Apache Spark 4.0.1
- Kafka (optional, for Kafka output)

### Dependencies

See `requirements.txt`:
- `pyspark` - Apache Spark
- `pandas` - Data manipulation
- `pyarrow` - Arrow data format
- `pydantic` - Data validation
- `kafka-python` - Kafka client
- `pytest` - Testing framework
- `pytest-mock` - Mock utilities for testing
- `setuptools` - Python setup utilities

## Installation

### 1. Set up Virtual Environment

```bash
python3 -m venv apache-spark
source apache-spark/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

### Basic CSV Processing (Default)

Reads from `data/data.csv`, validates, transforms, and writes to `data/out/`:

```bash
python ./src/application.py
```

### Custom Input/Output Paths

Use environment variables to specify custom paths:

```bash
INPUT_CSV_PATH="path/to/data.csv" OUTPUT_DIR="path/to/output" python ./src/application.py
```

### Enable Kafka Output

Write validated and transformed records to a Kafka topic:

```bash
ENABLE_KAFKA=true python ./src/application.py
```

### Custom Kafka Configuration

Specify Kafka broker addresses and topic:

```bash
ENABLE_KAFKA=true \
  KAFKA_BROKERS="broker1:9092,broker2:9092" \
  KAFKA_TOPIC="my-records-topic" \
  python ./src/application.py
```

### All Options Combined

```bash
ENABLE_KAFKA=true \
  INPUT_CSV_PATH="data/data.csv" \
  OUTPUT_DIR="data/custom_out" \
  KAFKA_BROKERS="localhost:9092" \
  KAFKA_TOPIC="validated-records" \
  python ./src/application.py
```

## Configuration Reference

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `INPUT_CSV_PATH` | `data/data.csv` | Path to input CSV file |
| `OUTPUT_DIR` | `data/out` | Output directory for CSV files |
| `ENABLE_KAFKA` | `false` | Enable Kafka output (`true`/`false`) |
| `KAFKA_BROKERS` | `localhost:9092` | Kafka broker addresses (comma-separated) |
| `KAFKA_TOPIC` | `validated-records` | Kafka topic name |

## Data Schema

The application validates records against the `PersonSchema`:

```python
{
  "name": str,      # Required, min length 1
  "age": int,       # Required, range 0-100
  "job": str        # Required, min length 1
}
```

## Module Descriptions

### `src/reader.py`
Reads CSV files into Spark DataFrames. Supports dynamic path configuration via environment variables.

```python
df = read_csv(spark, path=None)  # Uses INPUT_CSV_PATH if path is None
```

### `src/validator.py`
Validates DataFrame rows using Pydantic schemas. Returns validated models and raw dictionaries.

```python
validated_models, raw_dicts = validate_dataframe(df)
```

### `src/transformer.py`
Applies lightweight transformations to validated records:
- Strips whitespace
- Title-cases names and job titles

```python
transformed = transform_records(validated_dicts)
```

### `src/writer.py`
Writes records to CSV format using Spark.

```python
write_records_csv(spark, records, out_dir="data/out")
```

### `src/kafka_writer.py`
Publishes records as JSON to Kafka topics with error handling and retry logic.

```python
write_records_kafka(records, brokers="localhost:9092", topic="my-topic")
```

## Examples

### Test Kafka Connection

Use the provided example script to test Kafka connectivity:

```bash
KAFKA_BROKERS="localhost:9092" python examples/kafka_test.py
```

## Pipeline Flow

```
CSV Input
    ↓
[Reader] → DataFrame
    ↓
[Validator] → Pydantic Models + Raw Dicts
    ↓
[Transformer] → Transformed Records
    ↓
    ├─→ [CSV Writer] → data/out/
    └─→ [Kafka Writer] → (if ENABLE_KAFKA=true)
```

## Error Handling

- **Validation Errors**: Records that fail validation are logged but don't stop the pipeline
- **Kafka Errors**: Connection errors, timeouts, and failed sends are reported with retry logic
- **File I/O**: Output directories are created automatically if they don't exist

## Development

### Running Tests

The project includes **52 comprehensive unit and integration tests** with 100% pass rate.

**Quick Start:**

```bash
# Run all tests with verbose output
pytest tests/ -v

# Run tests with coverage report
pytest tests/ --cov=src --cov=config --cov-report=html

# Run specific test file
pytest tests/test_schema.py -v

# Run specific test class
pytest tests/test_schema.py::TestPersonSchema -v

# Run tests matching pattern
pytest tests/ -k "validate" -v

# Run tests in parallel (requires pytest-xdist)
pip install pytest-xdist
pytest tests/ -n auto
```

**Test Coverage:**

| Module | Tests | Focus Areas |
|--------|-------|-------------|
| Schema Validation | 18 | Age validation (0-100), whitespace handling, required fields |
| Configuration | 12 | Environment variables, defaults, case-insensitive flags |
| Transformation | 11 | Name/job normalization, whitespace, title-casing |
| Validator | 4 | DataFrame validation, model conversion, data integrity |
| Writer | 5 | CSV writing, directory creation, special character handling |
| Integration | 2 | Complete pipeline, error recovery with invalid records |

**Test Results:**
- ✅ **52 tests passed** in ~6.6 seconds
- ✅ All modules covered (src/, config/)
- ✅ Error scenarios tested
- ✅ Integration tests verify end-to-end flow

See `TESTING.md` for comprehensive testing guide with examples and CI/CD integration.

### Adding New Transformations

1. Add transformation logic to `src/transformer.py`
2. Update `transform_records()` function
3. Test with `INPUT_CSV_PATH="your_data.csv" python ./src/application.py`

### Adding New Output Format

1. Create `src/new_writer.py` with your writer function
2. Import in `src/application.py`
3. Add environment variable for enabling the output
4. Call in the main pipeline

## Troubleshooting

### ModuleNotFoundError for imports

Ensure you're running from the project root directory and the virtual environment is activated:

```bash
source apache-spark/bin/activate
python ./src/application.py
```

### Kafka connection failures

- Verify Kafka broker is running: `telnet localhost 9092`
- Check `KAFKA_BROKERS` environment variable
- Ensure topic exists or auto-create is enabled in Kafka broker config

### CSV not found

Set the correct input path:

```bash
INPUT_CSV_PATH="data/your_file.csv" python ./src/application.py
```

### Test failures

1. Check Python version: `python --version` (requires 3.13+)
2. Verify dependencies: `pip list | grep -E "(pytest|pydantic|pyspark)"`
3. Run single test: `pytest tests/test_schema.py::TestPersonSchema::test_valid_person -v`

## License

This project is for educational and development purposes.
