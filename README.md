# API Testing Framework

A production-ready, scalable API automation framework built with Python, Pytest, and best practices for enterprise-level testing.

## 🎯 Features

### Core Framework
- **Pytest-based** test execution with comprehensive reporting
- **Page Object Model-like structure** with API layer abstraction via `APIClient`
- **Environment-based configuration** (dev, qa, staging, prod)
- **Session, module, and function-level fixtures** for flexible test setup
- **Comprehensive logging** with colorized console output and file logging

### API Testing Capabilities
- **Base API Client** with request/response logging, retry logic, and timeout management
- **Reusable request wrapper** supporting GET, POST, PUT, PATCH, DELETE methods
- **Request body, path params, and query params** support
- **Response validators** with extensive assertion utilities
- **JSON Schema validation** support with detailed error reporting
- **Automatic Swagger/OpenAPI parsing** and endpoint discovery
- **Dynamic test generation** from Swagger specifications

### Advanced Features
- **Allure reporting integration** for detailed test reports
- **HTML report generation** with comprehensive metrics
- **Performance time validation** with configurable thresholds
- **Negative scenario support** with parametrization
- **Request/response masking** for sensitive data (passwords, tokens, etc.)
- **Proxy support** for corporate environments

### Code Quality
- **Clean architecture** with separation of concerns
- **Modular design** for easy extension and maintenance
- **Comprehensive comments** and docstrings
- **Type hints** for better IDE support and code clarity
- **Configuration management** through environment variables

## 📁 Project Structure

```
├── api_clients/                      # API client implementations
│   ├── __init__.py
│   └── base_client.py               # Base APIClient class
│
├── config/                           # Configuration management
│   ├── __init__.py
│   └── settings.py                  # Configuration classes and settings
│
├── test_data/                        # Test data files
│   └── test_payloads.json           # Sample test data/payloads
│
├── tests/                            # Test modules
│   ├── __init__.py
│   ├── base_test.py                 # Base test class with common utilities
│   ├── test_api_endpoints.py        # Example endpoint tests
│   └── test_swagger_endpoints.py    # Auto-generated Swagger tests
│
├── utilities/                        # Utility modules
│   ├── __init__.py
│   ├── logger.py                    # Logging configuration and utilities
│   ├── swagger_parser.py            # Swagger/OpenAPI specification parser
│   └── validators.py                # Response validation utilities
│
├── conftest.py                       # Pytest configuration and fixtures
├── pytest.ini                        # Pytest configuration
├── requirements.txt                  # Python dependencies
├── .env.sample                       # Sample environment configuration
└── README.md                         # This file
```

## 🚀 Quick Start

### 1. Prerequisites

- Python 3.8 or higher
- pip package manager

### 2. Installation

Clone or download the framework:

```bash
cd API-Testing/V1-Browfield-Script-Development
```

Create a virtual environment (recommended):

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configuration

Copy the sample environment file and configure for your environment:

```bash
copy .env.sample .env        # Windows
cp .env.sample .env          # Linux/Mac
```

Edit `.env` with your API configuration:

```dotenv
ENV=dev
BASE_URL_DEV=http://localhost:4000
SWAGGER_URL=http://localhost:4000/api-docs.json
LOG_LEVEL=INFO
```

### 4. Running Tests

#### Run all tests:

```bash
pytest
```

#### Run specific test file:

```bash
pytest tests/test_api_endpoints.py -v
```

#### Run tests with specific marker:

```bash
pytest -m smoke                    # Run smoke tests
pytest -m regression              # Run regression tests
pytest -m negative                # Run negative tests
pytest -m integration             # Run integration tests
```

#### Run with detailed output:

```bash
pytest -v --tb=short --capture=sys
```

#### Run with coverage report:

```bash
pytest --cov=api_clients --cov=utilities --cov-report=html
```

## 📊 Reporting

### HTML Report

HTML reports are automatically generated. View the latest report:

```bash
# Reports are saved to ./reports/report.html
# Open in your browser
start reports/report.html        # Windows
open reports/report.html         # Mac
xdg-open reports/report.html    # Linux
```

### Allure Report

Generate an Allure report:

```bash
allure serve allure-results
```

This will open an interactive Allure report in your default browser.

### Generate and serve Allure report:

```bash
# Ensure allure-commandline is installed
# Windows: choco install allure or download from https://github.com/allure-framework/allure2/releases
# Mac: brew install allure
# Linux: see https://docs.qameta.io/allure/

allure generate allure-results -o allure-report
allure serve allure-report
```

## 📝 Writing Tests

### Basic Test Example

```python
import pytest
from api_clients.base_client import APIClient
from tests.base_test import BaseAPITest

class TestUserAPI(BaseAPITest):
    """Test user API endpoints."""
    
    def test_get_user(self, api_client_function: APIClient):
        """Test GET user endpoint."""
        # Make request
        response, response_time = api_client_function.get('/api/users/1')
        
        # Validate
        self.assert_status_code((response, response_time), 200)
        self.assert_response_time((response, response_time), 1000)
        
        # Parse response
        data = self.assert_json_response((response, response_time))
        self.assert_field_exists(data, 'id')
        self.assert_field_exists(data, 'name')
```

### Using the Response Validator

```python
from utilities.validators import ResponseValidator

def test_with_response_validator(api_client_function):
    """Test with comprehensive response validation."""
    response, response_time = api_client_function.get('/api/items')
    
    validator = ResponseValidator(response, response_time)
    
    # Validate multiple aspects
    assert validator.validate_status_code(200)
    assert validator.validate_response_time(1000)
    assert validator.validate_response_type('json')
    assert validator.validate_required_fields(['id', 'name', 'status'])
    assert validator.validate_field_value('status', 'active')
    
    # Get summary
    summary = validator.get_validations_summary()
    print(f"Passed: {summary['passed']}/{summary['total_assertions']}")
```

### Using Parametrization

```python
@pytest.mark.parametrize("user_id,expected_status", [
    (1, 200),
    (2, 200),
    (999, 404),  # Non-existent user
])
def test_get_user_parametrized(api_client_function, user_id, expected_status):
    """Test GET user with different IDs."""
    response, response_time = api_client_function.get(f'/api/users/{user_id}')
    assert response.status_code == expected_status
```

### Using Test Data

```python
def test_create_user(api_client_function, load_test_data):
    """Test user creation with test data."""
    # Load test data
    test_data = load_test_data('test_payloads.json')
    payload = test_data['user_create']
    
    # Make request
    response, response_time = api_client_function.post('/api/users', data=payload)
    
    # Validate
    assert response.status_code == 201
```

### Swagger-Based Testing

The framework automatically discovers endpoints from your Swagger specification:

```python
# In test_swagger_endpoints.py
# Tests are auto-generated for all endpoints in your Swagger spec
# No additional test code needed!

pytest tests/test_swagger_endpoints.py -v
```

## 🔧 API Client Usage

### Basic Usage

```python
from api_clients.base_client import APIClient

# Create client
client = APIClient()

# GET request
response, response_time = client.get('/api/users')

# POST request
response, response_time = client.post('/api/users', data={'name': 'John'})

# With query parameters
response, response_time = client.get('/api/users', params={'page': 1, 'limit': 10})

# With custom headers
headers = {'X-Custom-Header': 'value'}
response, response_time = client.get('/api/users', headers=headers)

client.close()
```

### Using Context Manager (Recommended)

```python
from api_clients.base_client import APIClient

with APIClient() as client:
    response, response_time = client.get('/api/users')
    # Automatically cleaned up
```

### Authentication

```python
client = APIClient(auth_token='your-token-here')

# Or set token after creation
client.set_auth_token('your-token-here')

# Or via environment
# Set AUTH_TOKEN in .env file
```

## 🛠️ Configuration

### Environment Variables

All configuration is managed through environment variables in `.env`:

```dotenv
# Environment selection
ENV=dev|qa|staging|prod

# API Configuration
BASE_URL_DEV=http://localhost:4000
BASE_URL_QA=https://qa-api.example.com
SWAGGER_URL=http://localhost:4000/api-docs.json

# Request Configuration
REQUEST_TIMEOUT=30
CONNECTION_TIMEOUT=10

# Logging
LOG_LEVEL=INFO
LOG_FILE_PATH=./logs/automation.log

# Performance
PERFORMANCE_THRESHOLD_MS=1000

# Authentication
API_KEY=your-api-key
API_SECRET=your-secret
AUTH_TOKEN=your-bearer-token

# Debug
DEBUG_MODE=False
CAPTURE_REQUEST_RESPONSE=True
```

### Accessing Configuration

```python
from config.settings import Settings

# API settings
url = Settings.API.BASE_URL
timeout = Settings.API.REQUEST_TIMEOUT

# Logging settings
log_level = Settings.LOGGING.LOG_LEVEL

# Test settings
threshold = Settings.TEST.PERFORMANCE_THRESHOLD_MS
```

## 📋 Test Markers

The framework uses pytest markers for test organization:

- `@pytest.mark.smoke` - Quick smoke tests for basic connectivity
- `@pytest.mark.regression` - Full regression test suite
- `@pytest.mark.integration` - Integration tests
- `@pytest.mark.negative` - Negative test scenarios
- `@pytest.mark.performance` - Performance and load tests
- `@pytest.mark.slow` - Tests that take longer to execute
- `@pytest.mark.skip_prod` - Skip in production environment
- `@pytest.mark.critical` - Critical functionality tests

### Running Tests by Marker

```bash
pytest -m smoke              # Only smoke tests
pytest -m "smoke or regression"  # Smoke OR regression tests
pytest -m "not slow"         # Exclude slow tests
```

## 🔍 Logging

### Log Output

Logs are written to:
1. Console (color-coded)
2. File (`./logs/automation.log`)

### Log Levels

Configure in `.env`:
```dotenv
LOG_LEVEL=DEBUG|INFO|WARNING|ERROR|CRITICAL
```

### Request/Response Logging

Enable response body logging in `.env`:
```dotenv
CAPTURE_REQUEST_RESPONSE=True
DEBUG_MODE=True
```

## 🚀 CI/CD Integration

### GitHub Actions Example

Create `.github/workflows/api-tests.yml`:

```yaml
name: API Tests

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v2
    
    - name: Set up Python
      uses: actions/setup-python@v2
      with:
        python-version: 3.9
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
    
    - name: Run tests
      run: |
        pytest --alluredir=allure-results
    
    - name: Generate Allure report
      if: always()
      uses: simple-elf/allure-report-action@master
      with:
        allure_results: allure-results
        allure_history: allure-history
        keep_reports: 20
    
    - name: Deploy report
      if: always()
      uses: peaceiris/actions-gh-pages@v2
      env:
        PERSONAL_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        PUBLISH_DIR: allure-report
```

## 🧹 Code Quality

### Format Code

```bash
black .
```

### Check Code Style

```bash
flake8 .
```

### Sort Imports

```bash
isort .
```

## 📚 Best Practices

1. **Use fixtures** - Leverage pytest fixtures for setup/teardown
2. **Parametrize tests** - Use `@pytest.mark.parametrize` for multiple scenarios
3. **Separate concerns** - Keep test logic separate from assertions
4. **Use base classes** - Inherit from `BaseAPITest` for common functionality
5. **Add markers** - Mark tests appropriately (smoke, regression, etc.)
6. **Document tests** - Add docstrings explaining what is being tested
7. **Use descriptive names** - Test names should clearly indicate purpose
8. **Validate responses** - Always validate status code, schema, and key fields
9. **Handle errors** - Catch and log exceptions appropriately
10. **Keep tests independent** - Tests should not depend on execution order

## 🐛 Troubleshooting

### Import Errors
- Ensure you're in the correct directory
- Virtual environment is activated
- Dependencies installed: `pip install -r requirements.txt`

### Swagger Spec Not Loading
- Verify `SWAGGER_URL` in `.env` is correct
- Check that the Swagger endpoint is accessible
- Review logs for detailed error messages

### Tests Timeout
- Increase `REQUEST_TIMEOUT` in `.env`
- Check if the API is responding
- Use `pytest -m "not slow"` to skip slow tests

### Port Already in Use
- If using local test server, ensure previous instance is stopped
- Or use a different port in `.env`

## 📞 Support & Documentation

For detailed API client documentation, see [api_clients/base_client.py](api_clients/base_client.py)

For validator utilities, see [utilities/validators.py](utilities/validators.py)

For configuration options, see [config/settings.py](config/settings.py)

## 📄 License

[Add your license information here]

## ✨ Version History

### v1.0.0 - Initial Release
- Core framework with APIClient
- Pytest fixtures and configuration
- Response validators and assertion utilities
- Swagger parser with endpoint discovery
- Allure and HTML reporting
- Comprehensive logging

## 🤝 Contributing

[Add contribution guidelines]

---

**Happy Testing! 🎉**

For questions or issues, please check the documentation or review the example test files.
