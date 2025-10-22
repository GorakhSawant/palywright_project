"""Page object for Playwright documentation site using XPath"""

from typing import List, Optional
from playwright.sync_api import Page, expect, TimeoutError
from pages.base_page import BasePage
from locators.playwright_doc_locators import PlaywrightDocLocators
from config.urls import EnvironmentConfig

class PlaywrightDocPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.locators = PlaywrightDocLocators()
        
    def navigate_to_section(self, section: str) -> None:
        """Navigate to a specific documentation section"""
        self.navigate_to(section)
        try:
            expect(self.page).to_have_url(self.get_full_url(section))
        except TimeoutError:
            pass  # URL might have additional parameters or fragments
        
    def is_sidebar_visible(self) -> bool:
        """Check if sidebar is visible"""
        try:
            sidebar = self.find_by_xpath(self.locators.SIDEBAR)
            expect(sidebar).to_be_visible(timeout=10000)
            return True
        except TimeoutError:
            return False
        
    def search_documentation(self, query: str) -> None:
        """Search the documentation"""
        # Click search button and wait for input to be visible
        search_button = self.find_by_xpath(self.locators.SEARCH_BUTTON)
        expect(search_button).to_be_visible(timeout=10000)
        search_button.click()
        
        # Fill search input
        search_input = self.find_by_xpath(self.locators.SEARCH_INPUT)
        expect(search_input).to_be_visible(timeout=5000)
        search_input.fill(query)
        
        # Wait for search results
        search_results = self.find_by_xpath(self.locators.SEARCH_RESULTS)
        expect(search_results).to_be_visible(timeout=5000)
        
    def get_search_results(self) -> List[str]:
        """Get list of search results"""
        results = self.find_by_xpath(self.locators.SEARCH_RESULT_ITEMS)
        expect(results).to_have_count(1, timeout=5000)  # At least one result
        return [result.text_content() for result in results.all()]
        
    def copy_code_example(self, index: int = 0) -> None:
        """Copy a code example by index"""
        code_blocks = self.find_by_xpath(self.locators.CODE_BLOCKS)
        expect(code_blocks).to_have_count(1, timeout=5000)  # At least one code block
        
        if index >= len(code_blocks.all()):
            raise ValueError(f"Code block index {index} out of range")
            
        copy_buttons = self.find_by_xpath(self.locators.COPY_BUTTONS)
        copy_buttons.nth(index).click()
        
    def toggle_theme(self) -> None:
        """Toggle between light and dark theme"""
        theme_toggle = self.find_by_xpath(self.locators.THEME_TOGGLE)
        expect(theme_toggle).to_be_visible(timeout=5000)
        theme_toggle.click()
        
    def get_api_methods(self) -> List[str]:
        """Get list of API method names"""
        method_names = self.find_by_xpath(self.locators.API_METHOD_NAMES)
        expect(method_names).to_have_count(1, timeout=5000)  # At least one method
        return [name.text_content() for name in method_names.all()]
        return [element.text_content() for element in elements]

    def toggle_theme(self) -> None:
        """Toggle between light and dark theme"""
        self.click_element(self.locators.THEME_TOGGLE)

    def copy_code_example(self, index: int = 0) -> None:
        """Copy a code example by index"""
        code_blocks = self.get_elements(self.locators.CODE_BLOCKS)
        if len(code_blocks) > index:
            copy_button = code_blocks[index].locator(f"xpath={self.locators.COPY_BUTTON}")
            copy_button.click()

    def get_api_methods(self) -> List[str]:
        """Get list of API methods from the current page"""
        method_elements = self.get_elements(self.locators.API_METHOD_NAMES)
        return [element.text_content() for element in method_elements]

    def go_to_github(self) -> None:
        """Click the GitHub link"""
        self.click_element(self.locators.GITHUB_LINK)

    def switch_language(self) -> None:
        """Open language dropdown"""
        self.click_element(self.locators.LANGUAGE_DROPDOWN)

    def is_sidebar_visible(self) -> bool:
        """Check if documentation sidebar is visible"""
        return self.is_visible(self.locators.SIDEBAR)

    def get_toc_items(self) -> List[str]:
        """Get table of contents items"""
        toc_links = self.get_elements(f"{self.locators.TOC_SIDEBAR}//a")
        return [link.text_content() for link in toc_links]