"""Base locators that are common across pages"""

class BaseLocators:
    # Header locators
    HEADER_LOGO = "header >> img[alt='Logo']"
    HEADER_NAV = "nav.main-navigation"
    USER_MENU = "[data-testid='user-menu']"
    
    # Footer locators
    FOOTER = "footer.main-footer"
    COPYRIGHT_TEXT = "footer >> text=© 2025"
    
    # Common elements
    LOADING_SPINNER = "[data-testid='loading-spinner']"
    ERROR_MESSAGE = "[role='alert']"
    SUCCESS_MESSAGE = "[role='status']"
    
    # Common buttons
    SUBMIT_BUTTON = "button[type='submit']"
    CANCEL_BUTTON = "button:text('Cancel')"
    CLOSE_BUTTON = "button[aria-label='Close']"