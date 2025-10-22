from playwright.sync_api import Page

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        
    def navigate_to(self, url: str):
        """Navigate to the given URL"""
        self.page.goto(url)
        
    def get_title(self) -> str:
        """Get the page title"""
        return self.page.title()