# Tests

Unit tests for the project using pytest.

## Running Tests:
```bash
# Run all tests
pytest tests/

# Run with coverage
pytest --cov=scripts --cov=app tests/

# Run specific test file
pytest tests/test_data_loader.py
```

## Test Structure:
- `test_data_loader.py` - Tests for data loading functions
- `test_data_cleaner.py` - Tests for data cleaning functions
- `test_visualizations.py` - Tests for visualization functions
