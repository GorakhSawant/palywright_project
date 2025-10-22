import pytest
from typing import Generator
from playwright.sync_api import Playwright, Page, Browser, BrowserContext

@pytest.fixture
def context(playwright: Playwright) -> Generator[BrowserContext, None, None]:
    """Create a new browser context for each test"""
    browser = playwright.chromium.launch(headless=False)
    context = browser.new_context()
    yield context
    context.close()
    browser.close()

@pytest.fixture
def page(context: BrowserContext) -> Generator[Page, None, None]:
    """Create a new page for each test"""
    page = context.new_page()
    yield page
    page.close()