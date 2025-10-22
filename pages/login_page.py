from typing import Optional
from playwright.sync_api import Page
from pages.base_page import BasePage

class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.username_input = page.get_by_label("Username")
        self.password_input = page.get_by_label("Password")
        self.login_button = page.get_by_role("button", name="Login")
        
    def login(self, username: str, password: str) -> None:
        """Login with the given credentials"""
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
        
    def get_error_message(self) -> Optional[str]:
        """Get error message if present"""
        error_message = self.page.get_by_role("alert")
        if error_message.is_visible():
            return error_message.text_content()
        return None