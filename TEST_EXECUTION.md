# Running Playwright Tests

This guide explains how to run the Playwright tests in this project.

## Prerequisites

1. Make sure you have the virtual environment activated:
```powershell
# Windows
.\venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

2. Ensure all dependencies are installed:
```powershell
pip install -r requirements.txt
```

3. Install Playwright browsers:
```powershell
playwright install
```

## Basic Test Execution

1. Run all tests:
```powershell
pytest
```

2. Run specific test file:
```powershell
pytest tests/test_playwright_docs.py
```

3. Run with verbose output:
```powershell
pytest -v
```

## Browser Options

1. Choose specific browser:
```powershell
# Chromium (default)
pytest --browser chromium

# Firefox
pytest --browser firefox

# WebKit
pytest --browser webkit
```

2. Run in headed mode (visible browser):
```powershell
pytest --headed

# With slow motion
pytest --headed --slowmo 1000
```

## Test Selection

1. Run specific test by name:
```powershell
pytest -k "test_search_functionality"
```

2. Run tests by marker:
```powershell
# Smoke tests
pytest -m "smoke"

# Regression tests
pytest -m "regression"
```

3. Run until first failure:
```powershell
pytest -x
```

4. Run specific number of failures:
```powershell
pytest --maxfail=2
```

## Reporting Options

1. Generate HTML report:
```powershell
pytest --html=report.html
```

2. Show extra test summary:
```powershell
pytest -ra
```

## Debug Options

1. Enable debug logging:
```powershell
pytest --debug
```

2. Show print statements:
```powershell
pytest -s
```

## Common Combinations

1. Full test run with report:
```powershell
pytest --headed --browser chromium --html=report.html
```

2. Debug run with specific test:
```powershell
pytest -k "test_search" --headed --slowmo 1000 -v
```

3. Smoke test suite:
```powershell
pytest -m "smoke" --headed --html=smoke_report.html
```

## Test Markers

The following markers are available:
- `@pytest.mark.smoke`: Quick smoke tests
- `@pytest.mark.regression`: Full regression suite
- `@pytest.mark.slow`: Long-running tests

Example usage in test:
```python
@pytest.mark.smoke
def test_basic_search():
    # Test implementation
    pass
```

## Reports

- HTML reports are generated in the `reports` directory
- Screenshots of failed tests are saved in `reports/screenshots`
- Test results are displayed in the console with `-v` flag

## Troubleshooting

1. If browser doesn't start:
```powershell
playwright install
```

2. If tests hang:
```powershell
pytest --headed  # To see what's happening
```

3. For timeout issues:
```powershell
pytest --timeout=60  # Increase timeout to 60 seconds
```

4. Clear cache and temp files:
```powershell
pytest --cache-clear
```