"""Login page specific locators"""

class LoginPageLocators:
    # Login form
    LOGIN_FORM = "form#login-form"
    USERNAME_INPUT = "input[name='username']"
    PASSWORD_INPUT = "input[name='password']"
    LOGIN_BUTTON = "button:text('Login')"
    
    # Error messages
    INVALID_CREDENTIALS = "[data-testid='login-error']"
    ACCOUNT_LOCKED = "[data-testid='account-locked']"
    
    # Additional elements
    FORGOT_PASSWORD = "a:text('Forgot Password?')"
    REMEMBER_ME = "label:has-text('Remember me')"
    SIGN_UP_LINK = "a:text('Sign up')"