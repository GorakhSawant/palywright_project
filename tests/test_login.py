import pytest
from playwright.sync_api import Page
from pages.login_page import LoginPage

def test_successful_login(page: Page):
    """Test successful login with valid credentials"""
    login_page = LoginPage(page)
    login_page.navigate_to("https://example.com/login")  # Replace with your actual login URL
    login_page.login("test_user", "test_password")
    
    # Assert successful login
    assert page.url == "https://example.com/dashboard"  # Replace with your expected URL after login

def test_failed_login(page: Page):
    """Test failed login with invalid credentials"""
    login_page = LoginPage(page)
    login_page.navigate_to("https://example.com/login")  # Replace with your actual login URL
    login_page.login("invalid_user", "invalid_password")
    
    # Assert error message is displayed
    error_message = login_page.get_error_message()
    assert error_message is not None
    assert "Invalid credentials" in error_message