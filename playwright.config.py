# playwright.config.py

# See supported options at: https://playwright.dev/python/docs/test-configuration
config = {
    'timeout': 30000,  # Global timeout for all actions
    'expect_timeout': 5000,  # Timeout for expect statements
    'retries': 2,  # Number of retries for failed tests
    'use': {
        'headless': False,  # Run tests in headed mode
        'viewport': {'width': 1280, 'height': 720},
        'trace': 'on-first-retry',  # Record trace only on first retry of failed tests
        'video': 'retain-on-failure',  # Record video only for failed tests
        'screenshot': 'only-on-failure'  # Take screenshots only for failed tests
    }
}