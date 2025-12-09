# Testing Guide

This document covers the testing strategy and how to run tests for the Apache Spark Data Processing Pipeline.

## Test Coverage

The project includes **52 comprehensive unit and integration tests** covering all major modules:

### Test Files

- **`tests/test_config.py`** (12 tests)
  - Configuration loading and environment variables
  - Default values and custom values
  - Case-insensitive flags

- **`tests/test_schema.py`** (18 tests)
  - Pydantic schema validation
  - PersonSchema constraints (age range, min lengths)
  - Whitespace handling
  - Record validation (single and batch)

- **`tests/test_transformer.py`** (11 tests)
  - Name and job normalization
  - Whitespace stripping
  - Title-casing
  - Batch transformation
  - Data preservation

- **`tests/test_validator.py`** (4 tests)
  - DataFrame validation
  - Model to dictionary conversion
  - Data integrity checks

- **`tests/test_writer.py`** (5 tests)
  - CSV writing functionality
  - Directory creation
  - Special character handling
  - Empty record handling

- **`tests/test_integration.py`** (2 tests)
  - Complete pipeline (read → validate → transform → write)
  - Error handling in pipelines

## Running Tests

### Prerequisites

Install test dependencies:

```bash
source apache-spark/bin/activate
pip install pytest pytest-mock
```

### Run All Tests

```bash
pytest tests/ -v
```

### Run Tests with Coverage

```bash
pytest tests/ -v --cov=src --cov=config --cov-report=html
```

### Run Specific Test File

```bash
pytest tests/test_schema.py -v
```

### Run Specific Test Class

```bash
pytest tests/test_schema.py::TestPersonSchema -v
```

### Run Specific Test

```bash
pytest tests/test_schema.py::TestPersonSchema::test_valid_person -v
```

### Run Tests Matching Pattern

```bash
pytest tests/ -k "validate" -v
```

### Run Tests with Detailed Output

```bash
pytest tests/ -v --tb=long
```

### Run Tests Quietly

```bash
pytest tests/ -q
```

## Test Results

**Total Tests:** 52
**Pass Rate:** 100%
**Execution Time:** ~6.6 seconds

### Test Categories

| Category | Count | Status |
|----------|-------|--------|
| Configuration Tests | 12 | ✅ Passing |
| Schema Validation Tests | 18 | ✅ Passing |
| Transformation Tests | 11 | ✅ Passing |
| Validator Tests | 4 | ✅ Passing |
| Writer Tests | 5 | ✅ Passing |
| Integration Tests | 2 | ✅ Passing |

## Key Test Scenarios

### Schema Validation
- ✅ Valid person creation
- ✅ Whitespace stripping
- ✅ Age boundary validation (0-100)
- ✅ Required field validation
- ✅ Min length validation for strings
- ✅ Batch validation with error handling

### Configuration
- ✅ Default values
- ✅ Environment variable overrides
- ✅ Case-insensitive flags
- ✅ Comma-separated broker lists

### Data Transformation
- ✅ Name normalization (title-casing)
- ✅ Job normalization (title-casing)
- ✅ Whitespace handling
- ✅ None value handling
- ✅ Data preservation during transformation

### File Operations
- ✅ CSV writing
- ✅ Directory creation (including nested)
- ✅ Special character handling
- ✅ Empty record handling

### End-to-End Pipeline
- ✅ Complete data flow (read → validate → transform → write)
- ✅ Error recovery (invalid records are skipped)

## CI/CD Integration

### GitHub Actions Example

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: 3.13
      - name: Install dependencies
        run: |
          pip install -r requirements.txt
      - name: Run tests
        run: |
          pytest tests/ -v --cov=src --cov=config
```

## Troubleshooting

### ModuleNotFoundError

Ensure the project root is in your Python path:

```bash
cd /Users/polagani/Documents/01-apache-spark
source apache-spark/bin/activate
pytest tests/
```

### Warnings

You may see a Pydantic v2 deprecation warning about `Config` class. This is non-breaking and can be fixed by migrating to `ConfigDict`:

```python
from pydantic import ConfigDict

class PersonSchema(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)
```

### Test Failures

If tests fail:

1. Check Python version: `python --version` (requires 3.13+)
2. Verify dependencies: `pip list | grep -E "(pyspark|pytest|pydantic)"`
3. Run single test for debugging: `pytest tests/test_schema.py::TestPersonSchema::test_valid_person -v`

## Adding New Tests

### Test Template

```python
"""Unit tests for new module."""
import sys
sys.path.insert(0, '/Users/polagani/Documents/01-apache-spark')

import pytest
from src.your_module import your_function


class TestYourFunction:
    """Test your_function functionality."""

    def test_basic_case(self):
        """Test basic functionality."""
        result = your_function(args)
        assert result == expected

    def test_error_case(self):
        """Test error handling."""
        with pytest.raises(Exception):
            your_function(bad_args)
```

### Best Practices

1. **One assertion per test when possible**
2. **Clear, descriptive test names**
3. **Test both happy path and error cases**
4. **Use fixtures for common setup**
5. **Isolate tests (no dependencies between tests)**
6. **Clean up resources** (temp files, temp dirs)

## Performance

Tests execute in ~6.6 seconds. For large datasets:

```bash
# Run tests in parallel (requires pytest-xdist)
pip install pytest-xdist
pytest tests/ -n auto
```

## Coverage Reports

Generate HTML coverage reports:

```bash
pytest tests/ --cov=src --cov=config --cov-report=html
open htmlcov/index.html
```

## References

- [pytest Documentation](https://docs.pytest.org/)
- [pytest-mock Documentation](https://pytest-mock.readthedocs.io/)
- [Pydantic Validation](https://docs.pydantic.dev/)
