"""Locators for Playwright documentation site using XPath only"""

class PlaywrightDocLocators:
    # Navigation
    MAIN_NAV = "//nav[contains(@class, 'navbar')]"
    SEARCH_BUTTON = "//button[contains(@aria-label, 'Search')]"
    MOBILE_NAV_BUTTON = "//button[contains(@class, 'navbar__toggle')]"
    
    # Documentation elements
    SIDEBAR = "//aside[contains(@class, 'theme-doc-sidebar-container')]"
    MAIN_CONTENT = "//main[contains(@class, 'main-wrapper')]"
    
    # Search
    SEARCH_INPUT = "//input[@type='search' or contains(@class, 'DocSearch-Input')]"
    SEARCH_RESULTS = "//ul[@role='listbox']"
    SEARCH_RESULT_ITEMS = "//li[@role='option']"
    
    # Code examples
    CODE_BLOCKS = "//div[contains(@class, 'codeBlockContent')]"
    COPY_BUTTONS = "//button[contains(@class, 'copyButton')]"
    
    # API documentation
    API_METHOD_NAMES = "//h3[contains(@class, 'api-docs-method-name')]"
    API_METHOD_SIGNATURES = "//div[contains(@class, 'api-docs-method-signature-container')]"
    
    # Theme
    THEME_TOGGLE = "//button[contains(@class, 'darkToggleIcon')]"
    
    # Header elements
    GITHUB_LINK = {
        "css": "a.header-github-link",
        "xpath": "//a[contains(@class, 'header-github-link')]"
    }
    
    LANGUAGE_DROPDOWN = {
        "css": "button.navbar__link.navbar__item.navbar__link--active",
        "xpath": "//button[contains(@class, 'navbar__link') and contains(@class, 'navbar__item') and contains(@class, 'navbar__link--active')]"
    }
    
    # Theme
    THEME_TOGGLE = {
        "css": "button[data-theme-toggle]",
        "xpath": "//button[@data-theme-toggle]"
    }
    
    # Code examples
    CODE_BLOCKS = {
        "css": "div.codeBlockContent",
        "xpath": "//div[contains(@class, 'codeBlockContent')]"
    }
    
    COPY_BUTTON = {
        "css": "button.clean-btn.copyButton",
        "xpath": "//button[contains(@class, 'clean-btn') and contains(@class, 'copyButton')]"
    }
    
    # API documentation specific
    API_METHOD_LIST = {
        "css": "div.api-docs",
        "xpath": "//div[contains(@class, 'api-docs')]"
    }
    
    API_METHOD_NAMES = {
        "css": "h3.api-docs-method-name",
        "xpath": "//h3[contains(@class, 'api-docs-method-name')]"
    }
    
    # Footer
    FOOTER = {
        "css": "footer.footer",
        "xpath": "//footer[contains(@class, 'footer')]"
    }
    
    FOOTER_LINKS = {
        "css": "footer.footer a",
        "xpath": "//footer[contains(@class, 'footer')]//a"
    }
    
    # Examples of more complex XPath selectors
    
    # Find by text content
    LINK_BY_TEXT = lambda text: {
        "xpath": f"//a[contains(text(), '{text}')]"
    }
    
    # Find by multiple attributes
    BUTTON_WITH_ATTRIBUTES = {
        "xpath": "//button[@type='submit' and @disabled='disabled']"
    }
    
    # Find by parent-child relationship
    NESTED_ELEMENT = {
        "xpath": "//div[contains(@class, 'parent')]//span[contains(@class, 'child')]"
    }
    
    # Find by position
    FIRST_ELEMENT = {
        "xpath": "(//div[contains(@class, 'item')])[1]"
    }
    
    # Find by preceding or following elements
    ELEMENT_AFTER = {
        "xpath": "//div[@id='target']/following-sibling::div[1]"
    }