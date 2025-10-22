"""Login page implementation"""

from typing import Optional
from playwright.sync_api import Page
from pages.base_page import BasePage
from locators.login_locators import LoginPageLocators

class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.locators = LoginPageLocators()

    def login(self, username: str, password: str) -> None:
        """Login with the given credentials"""
        self.navigate_to('/login')  # Using endpoint from configuration
        self.fill_input(self.locators.USERNAME_INPUT, username)
        self.fill_input(self.locators.PASSWORD_INPUT, password)
        self.click_element(self.locators.LOGIN_BUTTON)
        self.wait_for_load()

    def get_error_message(self) -> Optional[str]:
        """Get error message if present"""
        if self.is_visible(self.locators.INVALID_CREDENTIALS):
            return self.get_text(self.locators.INVALID_CREDENTIALS)
        return None

    def click_forgot_password(self) -> None:
        """Click on forgot password link"""
        self.click_element(self.locators.FORGOT_PASSWORD)

    def click_sign_up(self) -> None:
        """Click on sign up link"""
        self.click_element(self.locators.SIGN_UP_LINK)

    def toggle_remember_me(self) -> None:
        """Toggle remember me checkbox"""
        self.click_element(self.locators.REMEMBER_ME)