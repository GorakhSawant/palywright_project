"""Base page object containing common methods and utilities for XPath-based selectors"""

from typing import Optional, Any, List
from playwright.sync_api import Page, Locator, expect
from config.urls import EnvironmentConfig

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.base_url = EnvironmentConfig.get_base_url()
        
    def find_by_xpath(self, xpath: str, wait: bool = True) -> Locator:
        """Find element by XPath with optional waiting"""
        locator = self.page.locator(xpath)
        if wait:
            expect(locator).to_be_visible()
        return locator
        
    def navigate_to(self, endpoint: str) -> None:
        """Navigate to a specific endpoint"""
        max_retries = 3
        retry_delay = 1000  # milliseconds
        
        full_url = self.get_full_url(endpoint)
        for attempt in range(max_retries):
            try:
                self.page.goto(full_url, wait_until='domcontentloaded')
                self.wait_for_load()
                break
            except Exception as e:
                if attempt == max_retries - 1:
                    raise e
                self.page.wait_for_timeout(retry_delay)
        
    def wait_for_load(self) -> None:
        """Wait for page to be fully loaded"""
        try:
            self.page.wait_for_load_state('networkidle', timeout=10000)
        except:
            pass  # Don't fail if networkidle times out
        self.page.wait_for_load_state('domcontentloaded')
        
    def get_full_url(self, endpoint: str) -> str:
        """Get full URL for a section/endpoint"""
        return EnvironmentConfig.get_full_url(endpoint)
        # Wait for loading spinner to disappear if present
        spinner = self.get_element("//div[contains(@class, 'loading-spinner')]")
        if spinner.is_visible():
            spinner.wait_for(state='hidden')

    def get_element(self, selector: str) -> Locator:
        """Get element by selector"""
        return self.page.locator(selector)

    def click_element(self, selector: str) -> None:
        """Click an element and wait for navigation if needed"""
        element = self.get_element(selector)
        element.click()
        self.wait_for_load()

    def fill_input(self, selector: str, value: str) -> None:
        """Fill an input field"""
        element = self.get_element(selector)
        element.fill(value)

    def get_text(self, selector: str) -> Optional[str]:
        """Get text content of an element"""
        element = self.get_element(selector)
        return element.text_content()

    def is_visible(self, selector: str) -> bool:
        """Check if element is visible"""
        return self.get_element(selector).is_visible()

    def expect_element(self, selector: str, state: str = 'visible', timeout: int = 5000) -> None:
        """Wait for element to be in expected state"""
        element = self.get_element(selector)
        expect(element).to_be_visible(timeout=timeout) if state == 'visible' else expect(element).to_be_hidden(timeout=timeout)

    def get_element(self, xpath: str) -> Locator:
        """Get element by XPath"""
        return self.page.locator(f"xpath={xpath}")

    def click_element(self, xpath: str) -> None:
        """Click an element using XPath"""
        self.get_element(xpath).click()
        self.wait_for_load()

    def fill_input(self, xpath: str, value: str) -> None:
        """Fill an input field using XPath"""
        self.get_element(xpath).fill(value)

    def get_text(self, xpath: str) -> Optional[str]:
        """Get text content of an element using XPath"""
        element = self.get_element(xpath)
        return element.text_content()

    def is_visible(self, xpath: str) -> bool:
        """Check if element is visible using XPath"""
        return self.get_element(xpath).is_visible()

    def get_elements(self, xpath: str) -> List[Locator]:
        """Get all elements matching the XPath"""
        return self.page.locator(f"xpath={xpath}").all()

    def get_element_count(self, xpath: str) -> int:
        """Get count of elements matching the XPath"""
        return self.page.locator(f"xpath={xpath}").count()

    def get_attribute(self, xpath: str, attribute: str) -> Optional[str]:
        """Get attribute value of element using XPath"""
        return self.get_element(xpath).get_attribute(attribute)

    def hover_element(self, xpath: str) -> None:
        """Hover over element using XPath"""
        self.get_element(xpath).hover()

    def press_key(self, xpath: str, key: str) -> None:
        """Press a key in element using XPath"""
        self.get_element(xpath).press(key)

    def get_by_text(self, text: str) -> Locator:
        """Get element containing text using XPath"""
        return self.page.locator(f"xpath=//*[contains(text(), '{text}')]")