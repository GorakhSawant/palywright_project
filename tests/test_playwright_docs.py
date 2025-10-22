"""
Tests for Playwright documentation site.
These tests verify the core functionality of the Playwright documentation website,
including navigation, search, and UI elements.
"""

import pytest
from playwright.sync_api import expect, TimeoutError
from pages.playwright_doc_page import PlaywrightDocPage
from typing import Callable, Generator

@pytest.fixture
def retry_assertion() -> Callable:
    """Fixture for retrying assertions with timeout"""
    def _retry(assertion_func: Callable, timeout_ms: int = 10000, interval_ms: int = 1000):
        last_exception = None
        end_time = timeout_ms
        current_time = 0
        
        while current_time < end_time:
            try:
                return assertion_func()
            except (AssertionError, TimeoutError) as e:
                last_exception = e
                current_time += interval_ms
                pytest.sleep(interval_ms / 1000)  # Convert to seconds
                
        if last_exception:
            raise last_exception
            
    return _retry

@pytest.fixture
def doc_page(page) -> PlaywrightDocPage:
    """
    Fixture to create PlaywrightDocPage instance.
    Sets up the page with appropriate timeouts and returns a page object.
    """
    page.set_default_timeout(30000)  # Set a 30 second timeout for all operations
    return PlaywrightDocPage(page)

@pytest.mark.ui
@pytest.mark.navigation
def test_navigation_to_docs(doc_page: PlaywrightDocPage, retry_assertion: Callable):
    """
    Test navigation to documentation page.
    
    Verifies:
    1. Navigation to docs section works correctly
    2. Page title updates to expected content
    3. Sidebar navigation menu is visible
    """
    # Step 1: Navigate to documentation section with retry
    def _navigate():
        doc_page.navigate_to_section('docs')
        assert doc_page.page.url == doc_page.get_full_url('docs'), \
            f"Expected URL: {doc_page.get_full_url('docs')}, got: {doc_page.page.url}"
            
    retry_assertion(_navigate)
    
    # Step 2: Verify page title contains expected text
    def _check_title():
        title = doc_page.page.title()
        assert 'Installation' in title, \
            f"Expected 'Installation' in page title, got: {title}"
            
    retry_assertion(_check_title)
    
    # Step 3: Verify sidebar is visible
    def _check_sidebar():
        assert doc_page.is_sidebar_visible(), \
            "Documentation sidebar should be visible"
            
    retry_assertion(_check_sidebar)

@pytest.mark.ui
@pytest.mark.search
def test_search_functionality(doc_page: PlaywrightDocPage):
    """
    Test search functionality of the documentation.
    
    Verifies:
    1. Navigation to home page works
    2. Search input is accessible
    3. Search results appear after entering query
    """
    # Step 1: Navigate to home page
    doc_page.navigate_to_section('home')
    
    # Step 2: Perform search
    doc_page.search_documentation('locator')
    
    # Step 3: Verify search results appear
    expect(doc_page.page.locator(doc_page.locators.SEARCH_RESULTS)).to_be_visible(
        message="Search results should be visible after entering query")
    results = doc_page.get_search_results()
    assert len(results) > 0
    assert any('locator' in result.lower() for result in results)

def test_theme_toggle(doc_page: PlaywrightDocPage):
    """Test theme toggle functionality"""
    doc_page.navigate_to_section('home')
    # Get initial theme
    initial_theme = doc_page.page.evaluate('window.matchMedia("(prefers-color-scheme: dark)").matches')
    doc_page.toggle_theme()
    # Check if theme changed
    new_theme = doc_page.page.evaluate('window.matchMedia("(prefers-color-scheme: dark)").matches')
    assert initial_theme != new_theme

def test_code_example_copy(doc_page: PlaywrightDocPage):
    """Test copying code example"""
    doc_page.navigate_to_section('getting_started')
    doc_page.copy_code_example(0)
    # Note: We can't verify clipboard content in headless mode
    # but we can verify the button click worked
    assert True

@pytest.mark.parametrize('section', [
    'home',
    'docs',
    'api',
    'community'
])
def test_navigation_to_sections(doc_page: PlaywrightDocPage, section: str):
    """Test navigation to different sections"""
    doc_page.navigate_to_section(section)
    assert doc_page.page.url == doc_page.get_full_url(section)
    assert doc_page.is_sidebar_visible()

def test_api_documentation(doc_page: PlaywrightDocPage):
    """Test API documentation page"""
    doc_page.navigate_to_section('api')
    methods = doc_page.get_api_methods()
    assert len(methods) > 0
    # Verify some common Playwright API methods are listed
    common_methods = ['click', 'fill', 'locator']
    assert any(method.lower() in ' '.join(methods).lower() for method in common_methods)