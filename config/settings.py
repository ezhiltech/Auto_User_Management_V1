"""
Configuration management system for API Testing Framework.

Handles environment-based configuration with support for:
- Multiple environments (dev, qa, staging, prod)
- Environment variables via .env files
- Centralized configuration access
"""

import os
from pathlib import Path
from typing import Optional
import logging

from dotenv import load_dotenv

# Get project root directory
PROJECT_ROOT = Path(__file__).parent.parent

# Load environment variables from .env file
ENV_FILE = PROJECT_ROOT / '.env'
if ENV_FILE.exists():
    load_dotenv(ENV_FILE)
else:
    # Try to load from .env.sample as fallback
    load_dotenv(PROJECT_ROOT / '.env.sample')


class Config:
    """Base configuration class."""
    
    @staticmethod
    def get(key: str, default: Optional[str] = None) -> str:
        """
        Get configuration value from environment variables.
        
        Args:
            key: Configuration key name
            default: Default value if key not found
            
        Returns:
            Configuration value or default
        """
        return os.getenv(key, default)
    
    @staticmethod
    def get_int(key: str, default: int = 0) -> int:
        """
        Get integer configuration value.
        
        Args:
            key: Configuration key name
            default: Default value if key not found
            
        Returns:
            Integer configuration value
        """
        value = os.getenv(key, default)
        return int(value) if value else default
    
    @staticmethod
    def get_bool(key: str, default: bool = False) -> bool:
        """
        Get boolean configuration value.
        
        Args:
            key: Configuration key name
            default: Default value if key not found
            
        Returns:
            Boolean configuration value
        """
        value = os.getenv(key, str(default)).lower()
        return value in ('true', '1', 'yes', 'on')


class APIConfig:
    """API-specific configuration."""
    
    # Environment
    ENV = Config.get('ENV', 'dev').lower()
    
    # Base URLs
    BASE_URLS = {
        'dev': Config.get('BASE_URL_DEV', 'http://localhost:4000'),
        'qa': Config.get('BASE_URL_QA', 'https://qa-api.example.com'),
        'staging': Config.get('BASE_URL_STAGING', 'https://staging-api.example.com'),
        'prod': Config.get('BASE_URL_PROD', 'https://api.example.com'),
    }
    
    BASE_URL = BASE_URLS.get(ENV, BASE_URLS['dev'])
    
    # Swagger/OpenAPI
    SWAGGER_URL = Config.get('SWAGGER_URL', 'http://localhost:4000/api-docs.json')
    
    # Timeout settings
    REQUEST_TIMEOUT = Config.get_int('REQUEST_TIMEOUT', 30)
    CONNECTION_TIMEOUT = Config.get_int('CONNECTION_TIMEOUT', 10)
    
    # Authentication
    API_KEY = Config.get('API_KEY', '')
    API_SECRET = Config.get('API_SECRET', '')
    AUTH_TOKEN = Config.get('AUTH_TOKEN', '')
    
    # Proxy settings
    PROXY_ENABLED = Config.get_bool('PROXY_ENABLED', False)
    PROXY_URL = Config.get('PROXY_URL', '')
    
    PROXIES = {
        'http': PROXY_URL,
        'https': PROXY_URL,
    } if PROXY_ENABLED and PROXY_URL else None


class LoggingConfig:
    """Logging configuration."""
    
    LOG_LEVEL = Config.get('LOG_LEVEL', 'INFO').upper()
    LOG_FILE_PATH = Path(Config.get('LOG_FILE_PATH', './logs/automation.log'))
    
    # Ensure logs directory exists
    LOG_FILE_PATH.parent.mkdir(parents=True, exist_ok=True)
    
    # Logging format
    LOG_FORMAT = (
        '%(asctime)s - %(name)s - %(levelname)s - '
        '[%(filename)s:%(lineno)d] - %(message)s'
    )
    
    DATE_FORMAT = '%Y-%m-%d %H:%M:%S'


class TestConfig:
    """Test-specific configuration."""
    
    # Performance threshold in milliseconds
    PERFORMANCE_THRESHOLD_MS = Config.get_int('PERFORMANCE_THRESHOLD_MS', 1000)
    
    # Debug mode
    DEBUG_MODE = Config.get_bool('DEBUG_MODE', False)
    CAPTURE_REQUEST_RESPONSE = Config.get_bool('CAPTURE_REQUEST_RESPONSE', True)
    
    # Allure reporting
    ALLURE_RESULTS_PATH = Path(Config.get('ALLURE_RESULTS_PATH', './allure-results'))
    ALLURE_REPORT_PATH = Path(Config.get('ALLURE_REPORT_PATH', './allure-report'))
    
    # Reports directory
    REPORTS_PATH = PROJECT_ROOT / 'reports'


class Settings:
    """
    Unified settings class providing access to all configuration.
    
    Usage:
        from config.settings import Settings
        
        url = Settings.API.BASE_URL
        timeout = Settings.API.REQUEST_TIMEOUT
        log_level = Settings.LOGGING.LOG_LEVEL
    """
    
    API = APIConfig
    LOGGING = LoggingConfig
    TEST = TestConfig
    PROJECT_ROOT = PROJECT_ROOT
    
    @classmethod
    def print_config(cls) -> None:
        """Print current configuration for debugging."""
        logging.info(f"Environment: {cls.API.ENV}")
        logging.info(f"Base URL: {cls.API.BASE_URL}")
        logging.info(f"Swagger URL: {cls.API.SWAGGER_URL}")
        logging.info(f"Log Level: {cls.LOGGING.LOG_LEVEL}")
        logging.info(f"Performance Threshold: {cls.TEST.PERFORMANCE_THRESHOLD_MS}ms")
