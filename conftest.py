"""
Pytest configuration and fixtures for API Testing Framework.

Provides:
- Session-level and module-level fixtures
- API client fixtures
- Swagger parser fixtures
- Test data fixtures
- Logging configuration
"""

import pytest
import json
from pathlib import Path
from typing import Generator, Dict, Any

from api_clients.base_client import APIClient
from utilities.swagger_parser import SwaggerParser
from utilities.logger import LoggerFactory
from config.settings import Settings


# Configure logging at session startup
def pytest_configure(config):
    """Pytest hook for initial configuration."""
    LoggerFactory.get_logger(__name__)
    Settings.print_config()


@pytest.fixture(scope='session')
def swagger_parser() -> SwaggerParser:
    """
    Session-level fixture providing Swagger parser.
    
    Yields:
        Configured SwaggerParser instance
    """
    parser = SwaggerParser(url=Settings.API.SWAGGER_URL)
    parser.parse_endpoints()
    
    yield parser


@pytest.fixture(scope='session')
def api_base_url() -> str:
    """
    Session-level fixture providing API base URL.
    
    Yields:
        API base URL
    """
    yield Settings.API.BASE_URL


@pytest.fixture(scope='module')
def api_client() -> Generator[APIClient, None, None]:
    """
    Module-level fixture providing API client.
    
    Yields:
        APIClient instance
    """
    client = APIClient(base_url=Settings.API.BASE_URL, timeout=Settings.API.REQUEST_TIMEOUT)
    
    yield client
    
    # Cleanup
    client.close()


@pytest.fixture(scope='function')
def api_client_function() -> Generator[APIClient, None, None]:
    """
    Function-level fixture providing API client (fresh instance per test).
    
    Yields:
        APIClient instance
    """
    client = APIClient(base_url=Settings.API.BASE_URL, timeout=Settings.API.REQUEST_TIMEOUT)
    
    yield client
    
    # Cleanup
    client.close()


@pytest.fixture(scope='session')
def test_data_dir() -> Path:
    """
    Session-level fixture providing test data directory path.
    
    Yields:
        Path to test_data directory
    """
    yield Settings.PROJECT_ROOT / 'test_data'


@pytest.fixture(scope='session')
def load_test_data() -> callable:
    """
    Session-level fixture providing function to load test data files.
    
    Yields:
        Function to load JSON test data files
    """
    def _load_data(filename: str) -> Dict[str, Any]:
        """
        Load test data from JSON file.
        
        Args:
            filename: Name of the test data file
            
        Returns:
            Loaded test data as dictionary
        """
        file_path = Settings.PROJECT_ROOT / 'test_data' / filename
        
        if not file_path.exists():
            raise FileNotFoundError(f"Test data file not found: {file_path}")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    yield _load_data


@pytest.fixture(scope='function')
def capture_logs(caplog):
    """
    Function-level fixture for capturing logs in tests.
    
    Yields:
        caplog fixture for log assertions
    """
    caplog.set_level('DEBUG')
    
    yield caplog


@pytest.fixture(scope='session', autouse=True)
def setup_teardown_session():
    """
    Session-level setup and teardown fixture.
    
    Yields:
        Nothing, just ensures setup/teardown happens
    """
    # Setup
    print("\n========================================")
    print("API Test Automation Framework - Starting")
    print(f"Environment: {Settings.API.ENV}")
    print(f"Base URL: {Settings.API.BASE_URL}")
    print("========================================\n")
    
    yield
    
    # Teardown
    print("\n========================================")
    print("API Test Automation Framework - Completed")
    print("========================================\n")


@pytest.fixture(scope='module', autouse=True)
def setup_teardown_module():
    """
    Module-level setup and teardown fixture.
    
    Yields:
        Nothing, just ensures setup/teardown happens per module
    """
    # Setup for each module
    import logging
    logger = logging.getLogger(__name__)
    logger.info(f"Starting test module: {__name__}")
    
    yield
    
    # Teardown for each module
    logger.info(f"Completed test module: {__name__}")


@pytest.fixture
def performance_timer():
    """
    Fixture for performance timing in tests.
    
    Yields:
        Function to measure execution time
    """
    import time
    
    class Timer:
        def __init__(self):
            self.start_time = None
            self.end_time = None
        
        def start(self):
            """Start timer."""
            self.start_time = time.time()
        
        def stop(self):
            """Stop timer."""
            self.end_time = time.time()
        
        def elapsed_ms(self) -> float:
            """Get elapsed time in milliseconds."""
            if self.start_time and self.end_time:
                return (self.end_time - self.start_time) * 1000
            return 0
        
        def __enter__(self):
            """Context manager entry."""
            self.start()
            return self
        
        def __exit__(self, exc_type, exc_val, exc_tb):
            """Context manager exit."""
            self.stop()
    
    yield Timer()


# Pytest hook for test reporting
def pytest_runtest_logreport(report):
    """
    Pytest hook for test result reporting.
    
    Used for additional logging and metrics collection.
    """
    if report.when == 'call':
        if report.outcome == 'passed':
            logger = LoggerFactory.get_logger(__name__)
            logger.info(f"✓ Test passed: {report.nodeid}")
        elif report.outcome == 'failed':
            logger = LoggerFactory.get_logger(__name__)
            logger.error(f"✗ Test failed: {report.nodeid}")
