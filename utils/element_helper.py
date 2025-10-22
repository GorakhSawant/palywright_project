from playwright.sync_api import Page
from typing import Optional

class ElementHelper:
    def __init__(self, page: Page):
        self.page = page
    
    def wait_for_element(self, selector: str, timeout: Optional[int] = None) -> bool:
        """Wait for an element to be visible"""
        try:
            self.page.wait_for_selector(selector, timeout=timeout or 5000)
            return True
        except:
            return False
    
    def is_element_visible(self, selector: str) -> bool:
        """Check if an element is visible on the page"""
        element = self.page.query_selector(selector)
        return element is not None and element.is_visible()
    
    def get_element_text(self, selector: str) -> Optional[str]:
        """Get text content of an element"""
        element = self.page.query_selector(selector)
        return element.text_content() if element else None