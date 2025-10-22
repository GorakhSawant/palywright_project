"""
Global pytest configuration and fixtures.
"""

import pytest
from typing import Generator, Dict, Any
from datetime import datetime
from playwright.sync_api import Playwright, Page, Browser, BrowserContext

def pytest_html_report_title(report):
    """Set the title of the HTML report."""
    report.title = "Playwright Documentation Test Report"

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Add extra test metadata to the report."""
    outcome = yield
    report = outcome.get_result()
    
    # Add test metadata
    test_metadata: Dict[str, Any] = {
        'name': item.name,
        'description': str(item.function.__doc__),
        'markers': [marker.name for marker in item.iter_markers()],
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
    }
    
    # Add test steps from docstring
    if report.when == 'call':
        docstring = str(item.function.__doc__ or '')
        steps = []
        for line in docstring.split('\n'):
            if 'Step' in line and ':' in line:
                steps.append(line.strip())
        if steps:
            test_metadata['steps'] = steps
    
    report.test_metadata = test_metadata

@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """Configure browser context for all tests."""
    return {
        **browser_context_args,
        "viewport": {"width": 1920, "height": 1080},
        "record_video_dir": "reports/videos",
        "record_har_path": "reports/network/trace.har"
    }

@pytest.fixture
def context(playwright: Playwright) -> Generator[BrowserContext, None, None]:
    """Create a new browser context for each test"""
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context(
        viewport={"width": 1920, "height": 1080},
        record_video_dir="reports/videos"
    )
    context.tracing.start(
        screenshots=True,
        snapshots=True
    )
    yield context
    context.tracing.stop(path=f"reports/traces/{datetime.now().strftime('%Y%m%d_%H%M%S')}_trace.zip")
    context.close()
    browser.close()

@pytest.fixture
def page(context: BrowserContext) -> Generator[Page, None, None]:
    """Create a new page for each test"""
    page = context.new_page()
    yield page
    page.close()

def pytest_configure(config):
    """Add custom markers to the pytest configuration."""
    config.addinivalue_line("markers", "ui: mark test as UI test")
    config.addinivalue_line("markers", "navigation: mark test as navigation test")
    config.addinivalue_line("markers", "search: mark test as search functionality test")