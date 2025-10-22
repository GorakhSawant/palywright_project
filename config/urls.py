"""Configuration file for Playwright documentation site URLs"""

class EnvironmentConfig:
    # Base URL for Playwright documentation
    BASE_URL = 'https://playwright.dev'

    # Documentation endpoints
    ENDPOINTS = {
        'home': '/python/',
        'docs': '/python/docs/intro',
        'api': '/python/docs/api/class-playwright',
        'community': '/python/community/welcome',
        'getting_started': '/python/docs/intro',
        'installation': '/python/docs/installation',
        'examples': '/python/docs/examples',
        'test_runner': '/python/docs/test-runners'
    }

    @classmethod
    def get_base_url(cls) -> str:
        """Get base URL for Playwright documentation"""
        return cls.BASE_URL
        
    @classmethod
    def get_full_url(cls, section: str) -> str:
        """Get full URL for a section"""
        if section in cls.ENDPOINTS:
            return f"{cls.BASE_URL}{cls.ENDPOINTS[section]}"
        return f"{cls.BASE_URL}/{section}"
        """Get base URL"""
        return cls.BASE_URL

    @classmethod
    def get_full_url(cls, endpoint: str) -> str:
        """Get full URL for specified endpoint"""
        if endpoint.startswith('http'):
            return endpoint
        # If it's a known endpoint key, use the mapped value
        if endpoint in cls.ENDPOINTS:
            endpoint = cls.ENDPOINTS[endpoint]
        return f"{cls.BASE_URL}{endpoint}"