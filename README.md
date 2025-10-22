# Playwright Testing Project

This project demonstrates automated testing using Playwright with Python and pytest.

## Project Structure

```
playwright_project/
├── pages/               # Page Object Models
│   ├── base_page.py    # Base page with common functionality
│   └── login_page.py   # Login page specific actions
├── tests/              # Test files
│   ├── conftest.py     # pytest fixtures and configuration
│   └── test_login.py   # Login tests
├── utils/              # Utility functions and helpers
│   └── element_helper.py
├── data/               # Test data files
├── pytest.ini         # pytest configuration
├── playwright.config.py # Playwright configuration
└── requirements.txt    # Project dependencies
```

## Setup Instructions

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # Windows
   source venv/bin/activate # Linux/Mac
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Install Playwright browsers:
   ```bash
   playwright install
   ```

## Running Tests

To run all tests:
```bash
pytest
```

To run specific test file:
```bash
pytest tests/test_login.py
```

To run tests with specific marker:
```bash
pytest -m smoke
```

## Test Report

HTML reports are generated automatically in the `reports` directory after test execution.

## Configuration

- `pytest.ini`: Contains pytest configuration settings
- `playwright.config.py`: Contains Playwright-specific settings

## Page Object Model

The project follows the Page Object Model pattern:
- `BasePage`: Contains common functionality for all pages
- `LoginPage`: Example page object for login functionality

## Utilities

- `ElementHelper`: Provides helper methods for element interactions

## Best Practices

1. Use Page Object Model for better maintainability
2. Keep tests independent and atomic
3. Use meaningful test names and descriptions
4. Follow AAA pattern (Arrange-Act-Assert)
5. Use appropriate waits and assertions
6. Keep configuration separate from test code