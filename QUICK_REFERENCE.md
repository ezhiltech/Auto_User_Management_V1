# API Testing Framework - Quick Reference

## 🚀 Quick Start (5 Minutes)

```bash
# 1. Setup environment
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure API
cp .env.sample .env
# Edit .env with your API URL

# 4. Run tests
pytest

# 5. View report
# Open reports/report.html in browser
```

## 📝 Writing a Simple Test

```python
import pytest
from api_clients.base_client import APIClient

def test_get_users(api_client_function: APIClient):
    """Test getting users list."""
    response, response_time = api_client_function.get('/api/users')
    
    assert response.status_code == 200
    assert response_time < 1000  # milliseconds
    
    data = response.json()
    assert isinstance(data, list)
```

## 🎯 Common Test Patterns

### GET Request
```python
response, time_ms = client.get('/api/users')
```

### POST Request
```python
payload = {'name': 'John', 'email': 'john@example.com'}
response, time_ms = client.post('/api/users', data=payload)
```

### With Query Parameters
```python
params = {'page': 1, 'limit': 10}
response, time_ms = client.get('/api/users', params=params)
```

### With Custom Headers
```python
headers = {'X-Custom': 'value'}
response, time_ms = client.get('/api/users', headers=headers)
```

## ✅ Common Assertions

```python
# Status code
assert response.status_code == 200

# Response time
assert response_time < 1000

# JSON response
data = response.json()
assert isinstance(data, dict)

# Field exists
assert 'id' in data
assert data['id'] is not None

# Field value
assert data['status'] == 'active'

# Using base class
self.assert_status_code((response, time_ms), 200)
self.assert_response_time((response, time_ms), 1000)
```

## 📊 Response Validation

```python
from utilities.validators import ResponseValidator

validator = ResponseValidator(response, response_time)

validator.validate_status_code(200)
validator.validate_response_time(1000)
validator.validate_response_type('json')
validator.validate_required_fields(['id', 'name'])
validator.validate_field_value('status', 'active')

summary = validator.get_validations_summary()
print(f"Passed: {summary['passed']}/{summary['total_assertions']}")
```

## 📋 Using Test Data

```python
# Load from test_data/test_payloads.json
def test_create_user(api_client_function, load_test_data):
    test_data = load_test_data('test_payloads.json')
    payload = test_data['user_create']
    
    response, _ = api_client_function.post('/api/users', data=payload)
    assert response.status_code == 201
```

## 🔀 Parametrized Tests

```python
@pytest.mark.parametrize("user_id,expected_status", [
    (1, 200),
    (2, 200),
    (999, 404),
])
def test_get_user(api_client_function, user_id, expected_status):
    response, _ = api_client_function.get(f'/api/users/{user_id}')
    assert response.status_code == expected_status
```

## 🏷️ Test Markers

```python
# Mark as smoke test
@pytest.mark.smoke
def test_api_connectivity():
    pass

# Mark as regression test
@pytest.mark.regression
def test_full_scenario():
    pass

# Mark as negative test
@pytest.mark.negative
def test_invalid_input():
    pass
```

## 📍 Running Tests

```bash
# All tests
pytest

# Specific file
pytest tests/test_api_endpoints.py

# Specific test
pytest tests/test_api_endpoints.py::TestGetEndpoints::test_get_api_success

# Smoke tests only
pytest -m smoke

# Verbose output
pytest -v

# With coverage
pytest --cov=api_clients --cov-report=html

# Stop on first failure
pytest -x

# Show print statements
pytest -s

# Run last failed test
pytest --lf

# Run failed tests first
pytest --ff
```

## 📊 Reports

```bash
# HTML Report (auto-generated)
# View in browser: reports/report.html

# Allure Report
allure serve allure-results

# Coverage Report
# View in browser: htmlcov/index.html
```

## 🔧 Configuration

Edit `.env` to configure:

```dotenv
# API URL
ENV=dev
BASE_URL_DEV=http://localhost:4000

# Swagger/OpenAPI spec
SWAGGER_URL=http://localhost:4000/api-docs.json

# Authentication
AUTH_TOKEN=your-token-here
API_KEY=your-key-here

# Request timing
REQUEST_TIMEOUT=30
PERFORMANCE_THRESHOLD_MS=1000

# Logging
LOG_LEVEL=INFO

# Debug
DEBUG_MODE=False
CAPTURE_REQUEST_RESPONSE=True
```

## 🔌 APIClient Methods

```python
from api_clients.base_client import APIClient

client = APIClient()

# Requests
response, time_ms = client.get(endpoint, params={}, headers={})
response, time_ms = client.post(endpoint, data={})
response, time_ms = client.put(endpoint, data={})
response, time_ms = client.patch(endpoint, data={})
response, time_ms = client.delete(endpoint)

# Authentication
client.set_auth_token('token-value')

# Custom headers
client.set_custom_header('X-Header', 'value')
client.remove_custom_header('X-Header')

# Cleanup
client.close()

# Or use context manager
with APIClient() as client:
    response, _ = client.get('/api/users')
```

## 🛠️ Accessing Configuration

```python
from config.settings import Settings

# API settings
url = Settings.API.BASE_URL
timeout = Settings.API.REQUEST_TIMEOUT
swagger_url = Settings.API.SWAGGER_URL

# Logging
log_level = Settings.LOGGING.LOG_LEVEL

# Test settings
threshold = Settings.TEST.PERFORMANCE_THRESHOLD_MS
```

## 📝 Logging

```python
from utilities.logger import api_logger, logger

# Logging request/response
api_logger.log_request('GET', url, headers, params, data)
api_logger.log_response(status_code, response_time, response_data)

# Logging assertions
api_logger.log_assertion('Test Name', passed=True, message="Optional message")

# Generic logging
logger.info("This is info")
logger.error("This is error")
logger.debug("Debug message")
```

## 🔍 Swagger Parser

```python
from utilities.swagger_parser import SwaggerParser

parser = SwaggerParser()
parser.parse_endpoints()

# Get all endpoints
endpoints = parser.endpoints

# Get specific endpoint
endpoint = parser.get_endpoint('GET', '/api/users')

# Get endpoints by tag
user_endpoints = parser.get_endpoints_by_tag('users')

# API info
info = parser.get_api_info()
print(f"{info['title']} v{info['version']}")

# Export endpoints
parser.export_endpoints('endpoints.json')
```

## 🐛 Debugging Tips

```bash
# Show print statements
pytest -s

# Drop into debugger on failure
pytest --pdb

# Verbose output
pytest -vv --tb=long

# Show local variables
pytest --showlocals

# Check what tests will run
pytest --collect-only

# Run tests in order
pytest -p no:randomly
```

## 📂 File Locations

```
.
├── api_clients/base_client.py      # Main APIClient class
├── config/settings.py              # Configuration
├── utilities/logger.py             # Logging utilities
├── utilities/validators.py         # Response validators
├── utilities/swagger_parser.py     # Swagger parser
├── tests/base_test.py             # Base test class
├── tests/test_api_endpoints.py    # Example tests
├── tests/test_swagger_endpoints.py # Swagger-based tests
├── test_data/test_payloads.json   # Test data
├── conftest.py                     # Pytest fixtures
├── pytest.ini                      # Pytest config
├── .env.sample                     # Config template
└── README.md                       # Full documentation
```

## 🎓 Common Workflows

### Create a new test file
```python
# tests/test_users.py
import pytest
from api_clients.base_client import APIClient
from tests.base_test import BaseAPITest

class TestUserAPI(BaseAPITest):
    """Test user API endpoints."""
    
    def test_create_user(self, api_client_function, load_test_data):
        """Test creating a new user."""
        test_data = load_test_data('test_payloads.json')
        
        response, time_ms = api_client_function.post(
            '/api/users',
            data=test_data['user_create']
        )
        
        self.assert_status_code((response, time_ms), 201)
        self.assert_response_time((response, time_ms), 1000)
```

### Add test data
```json
// test_data/test_payloads.json
{
  "user_create": {
    "name": "John Doe",
    "email": "john@example.com"
  }
}
```

### Run and debug
```bash
# Run with verbose output
pytest tests/test_users.py -v

# Run with print statements
pytest tests/test_users.py -v -s

# Run with debugger on failure
pytest tests/test_users.py --pdb
```

## 💡 Pro Tips

1. **Use context manager** - `with APIClient() as client:` auto-closes
2. **Parametrize similar tests** - Reduces code duplication
3. **Use fixtures** - DRY principle for test setup
4. **Add docstrings** - Explains what test is validating
5. **Use base class** - Inherit from `BaseAPITest` for utilities
6. **Check logs** - Review `logs/automation.log` when tests fail
7. **Test isolation** - Each test should be independent
8. **Fast tests first** - Order tests by speed for quick feedback
9. **Reuse test data** - Create common payloads in `test_payloads.json`
10. **Use markers** - Organize tests with pytest markers

## 🎉 You're Ready!

For detailed information, see [README.md](README.md) and [SETUP_GUIDE.md](SETUP_GUIDE.md).

---

**Happy Testing!** 🚀
