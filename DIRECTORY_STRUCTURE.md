# Project Directory Structure

This document provides a detailed breakdown of the API Testing Framework directory structure and file purposes.

## Complete Directory Tree

```
API-Testing/V1-Browfield-Script-Development/
│
├── .github/                                    # GitHub configuration
│   └── workflows/
│       └── api-tests.yml                      # GitHub Actions CI/CD workflow
│
├── api_clients/                                # API client implementations
│   ├── __init__.py                            # Package initialization
│   └── base_client.py                         # Main APIClient class (300+ lines)
│       ├── APIClient                          # Main API client class
│       │   ├── __init__()                     # Initialize client
│       │   ├── get()                          # GET requests
│       │   ├── post()                         # POST requests
│       │   ├── put()                          # PUT requests
│       │   ├── patch()                        # PATCH requests
│       │   ├── delete()                       # DELETE requests
│       │   ├── request()                      # Generic HTTP request
│       │   ├── set_auth_token()               # Set authentication
│       │   ├── set_custom_header()            # Add custom headers
│       │   └── close()                        # Close session
│
├── config/                                     # Configuration management
│   ├── __init__.py                            # Package initialization
│   └── settings.py                            # Configuration classes (250+ lines)
│       ├── Config                             # Base configuration class
│       ├── APIConfig                          # API settings
│       ├── LoggingConfig                      # Logging settings
│       ├── TestConfig                         # Test settings
│       └── Settings                           # Unified settings access
│
├── test_data/                                  # Test data files
│   └── test_payloads.json                     # Sample API request payloads
│
├── tests/                                      # Test modules
│   ├── __init__.py                            # Package initialization
│   ├── base_test.py                           # Base test class (200+ lines)
│   │   └── BaseAPITest                        # Common test utilities
│   │       ├── assert_status_code()
│   │       ├── assert_response_time()
│   │       ├── assert_json_response()
│   │       ├── assert_field_exists()
│   │       ├── assert_field_value()
│   │       └── assert_array_length()
│   ├── test_api_endpoints.py                  # Example API tests (400+ lines)
│   │   ├── TestGetEndpoints                   # GET endpoint tests
│   │   ├── TestPostEndpoints                  # POST endpoint tests
│   │   ├── TestPutEndpoints                   # PUT endpoint tests
│   │   ├── TestDeleteEndpoints                # DELETE endpoint tests
│   │   ├── TestResponseValidation             # Validator examples
│   │   └── TestErrorHandling                  # Error scenario tests
│   └── test_swagger_endpoints.py              # Swagger/OpenAPI tests (300+ lines)
│       ├── TestSwaggerEndpoints               # Dynamic endpoint tests
│       └── TestSwaggerSpecs                   # Swagger spec validation
│
├── utilities/                                  # Utility modules
│   ├── __init__.py                            # Package initialization
│   ├── logger.py                              # Logging utilities (350+ lines)
│   │   ├── LoggerFactory                      # Logger creation & configuration
│   │   └── APILogger                          # API request/response logging
│   ├── swagger_parser.py                      # Swagger spec parser (350+ lines)
│   │   └── SwaggerParser                      # OpenAPI/Swagger 2.0 parser
│   │       ├── parse_endpoints()
│   │       ├── get_endpoint()
│   │       ├── get_endpoints_by_tag()
│   │       ├── get_api_info()
│   │       └── export_endpoints()
│   └── validators.py                          # Response validators (450+ lines)
│       ├── ResponseValidator                  # Response validation class
│       │   ├── validate_status_code()
│       │   ├── validate_response_time()
│       │   ├── validate_schema()
│       │   ├── validate_required_fields()
│       │   ├── validate_field_value()
│       │   ├── validate_field_type()
│       │   ├── validate_response_type()
│       │   ├── validate_headers_present()
│       │   └── get_validations_summary()
│       └── SchemaValidator                    # JSON schema validator
│           ├── validate_against_schema()
│           └── get_schema_violations()
│
├── reports/                                    # Test reports (auto-generated)
│   └── report.html                            # HTML test report
│
├── allure-results/                            # Allure report data (auto-generated)
│
├── logs/                                       # Test logs (auto-generated)
│   └── automation.log                         # Main test log file
│
├── .env.sample                                # Sample environment configuration
│   │                                          # Configure for: dev, qa, staging, prod
│   │                                          # Base URLs, authentication, timeouts
│   └── (Copy to .env before running tests)
│
├── .gitignore                                 # Git ignore patterns
│
├── conftest.py                                # Pytest configuration (300+ lines)
│   │                                          # Fixtures and hooks
│   ├── Session-level fixtures:
│   │   ├── swagger_parser                    # Swagger spec parser
│   │   ├── api_base_url                      # API base URL
│   │   ├── test_data_dir                     # Test data directory
│   │   └── load_test_data()                  # Load JSON test data
│   ├── Module-level fixtures:
│   │   └── api_client                        # Reusable API client
│   ├── Function-level fixtures:
│   │   ├── api_client_function               # Fresh client per test
│   │   ├── capture_logs                      # Log capture
│   │   └── performance_timer                 # Response time measurement
│   └── Pytest hooks:
│       ├── pytest_configure()                # Initial setup
│       └── pytest_runtest_logreport()        # Test result reporting
│
├── pytest.ini                                 # Pytest configuration
│   │                                          # Test discovery, markers, reporting options
│   ├── Test markers:
│   │   ├── smoke         - Quick sanity checks
│   │   ├── regression    - Full regression suite
│   │   ├── integration   - Integration tests
│   │   ├── negative      - Negative scenarios
│   │   ├── performance   - Performance tests
│   │   ├── slow          - Long-running tests
│   │   ├── skip_prod     - Skip in production
│   │   └── critical      - Critical tests
│   └── Options:
│       ├── Allure report directory: ./allure-results
│       ├── HTML report: ./reports/report.html
│       └── Coverage: api_clients, utilities
│
├── requirements.txt                           # Python dependencies
│   │                                          # All necessary packages for the framework
│   ├── Testing: pytest, pytest-asyncio, pytest-cov, pytest-timeout
│   ├── API: requests, httpx
│   ├── Validation: jsonschema, pydantic
│   ├── Reporting: allure-pytest, pytest-html
│   ├── Configuration: python-dotenv, PyYAML
│   └── Utilities: colorlog, faker
│
├── README.md                                  # Full documentation (4000+ lines)
│   ├── Features overview
│   ├── Project structure
│   ├── Quick start guide
│   ├── Installation instructions
│   ├── Configuration guide
│   ├── Writing tests guide
│   ├── API client examples
│   ├── Response validation examples
│   ├── Test markers explanation
│   ├── Logging guide
│   ├── CI/CD integration
│   ├── Best practices
│   ├── Troubleshooting
│   └── Version history
│
├── SETUP_GUIDE.md                             # Setup instructions (2000+ lines)
│   ├── Prerequisites
│   ├── Step-by-step setup
│   ├── Virtual environment setup
│   ├── Dependency installation
│   ├── Environment configuration
│   ├── Verification checklist
│   ├── First test run
│   ├── Report viewing
│   ├── Troubleshooting
│   └── Learning path
│
├── QUICK_REFERENCE.md                         # Quick reference guide (1000+ lines)
│   ├── 5-minute quick start
│   ├── Common test patterns
│   ├── Common assertions
│   ├── Response validation
│   ├── Running tests commands
│   ├── Report generation
│   ├── APIClient reference
│   ├── Configuration access
│   ├── Debugging tips
│   └── Pro tips
│
└── IMPLEMENTATION_SUMMARY.md                  # This implementation summary
    └── Complete overview of what was created
```

## Directory Descriptions

### `/api_clients/`
**Purpose:** API client implementations
- **base_client.py** - Main `APIClient` class for all HTTP requests
- Handles request/response logging, retry logic, authentication, timeouts
- Supports GET, POST, PUT, PATCH, DELETE methods

### `/config/`
**Purpose:** Configuration management
- **settings.py** - Configuration classes for environment-based settings
- Loads configuration from `.env` file
- Supports multiple environments (dev, qa, staging, prod)
- Centralized access to all configuration values

### `/test_data/`
**Purpose:** Test data storage
- **test_payloads.json** - Sample API request payloads
- Can be expanded with additional test data files
- Tests load data using `load_test_data()` fixture

### `/tests/`
**Purpose:** Test modules
- **base_test.py** - Base test class with common assertion methods
- **test_api_endpoints.py** - Comprehensive test examples covering all HTTP methods
- **test_swagger_endpoints.py** - Auto-generated tests from Swagger spec

### `/utilities/`
**Purpose:** Utility modules
- **logger.py** - Logging configuration and request/response logging
- **swagger_parser.py** - Swagger/OpenAPI specification parser for endpoint discovery
- **validators.py** - Response validation and assertion utilities

### `/reports/`
**Purpose:** Test reports (auto-generated)
- Created after first test run
- Contains HTML test report with detailed metrics

### `/allure-results/`
**Purpose:** Allure report data (auto-generated)
- Created when running tests with `--alluredir` option
- Used to generate interactive Allure reports

### `/logs/`
**Purpose:** Test execution logs (auto-generated)
- Created on first test run
- Contains `automation.log` with all test execution details

## Key Files Explained

### `.env.sample`
Template for environment configuration. Copy to `.env` and customize for your API.
```
ENV=dev
BASE_URL_DEV=http://localhost:4000
SWAGGER_URL=http://localhost:4000/api-docs.json
```

### `conftest.py`
Pytest configuration and fixtures. Defines:
- Session-level fixtures for shared resources
- Module-level fixtures for reusable clients
- Function-level fixtures for test isolation
- Pytest hooks for setup/teardown

### `pytest.ini`
Pytest configuration file. Specifies:
- Test discovery patterns
- Custom pytest markers
- Report output directories
- Timeout settings
- Coverage options

### `requirements.txt`
All Python package dependencies needed for the framework.

## File Sizes

| File | Lines | Purpose |
|------|-------|---------|
| base_client.py | 350+ | API client wrapper |
| settings.py | 250+ | Configuration management |
| validators.py | 450+ | Response validation |
| swagger_parser.py | 350+ | Swagger parsing |
| logger.py | 350+ | Logging utilities |
| test_api_endpoints.py | 400+ | Example tests |
| test_swagger_endpoints.py | 300+ | Swagger-based tests |
| conftest.py | 300+ | Pytest fixtures |
| README.md | 4000+ | Full documentation |
| SETUP_GUIDE.md | 2000+ | Setup instructions |

## Total Code Statistics

- **Total Python files:** 15+
- **Total configuration files:** 5+
- **Total documentation:** 4000+ lines
- **Total code:** 3000+ lines
- **Test examples:** 50+ scenarios

## Directory Creation Order

The framework was created in this logical order:

1. Folder structure (7 main directories)
2. Package initialization files (`__init__.py`)
3. Configuration system (config/)
4. Utilities (utilities/)
5. API client (api_clients/)
6. Test framework (tests/)
7. Fixtures (conftest.py)
8. Test configuration (pytest.ini)
9. Documentation (README.md, etc.)
10. CI/CD (GitHub Actions)
11. Version control (.gitignore)

## Usage Tips

### Finding Files
- API client code → `/api_clients/base_client.py`
- Test examples → `/tests/test_*.py`
- Configuration → `/config/settings.py`
- Utilities → `/utilities/`
- Test data → `/test_data/`

### Common Modifications
- Add test data → `/test_data/`
- Write new tests → `/tests/test_new_feature.py`
- Extend validators → `/utilities/validators.py`
- New fixtures → `conftest.py`
- Update config → `.env`

### Generated Files (Gitignored)
- Reports → `/reports/`
- Allure results → `/allure-results/`
- Logs → `/logs/`
- Virtual environment → `/venv/`
- Python cache → `__pycache__/`
- Coverage → `/htmlcov/`

## Best Practices

1. **Keep test data organized** - Add relevant data to `/test_data/`
2. **Extend base test class** - Inherit from `BaseAPITest` for common utilities
3. **Use fixtures** - Leverage `conftest.py` fixtures instead of creating new ones
4. **Document test purpose** - Add docstrings to all test methods
5. **Update configuration** - Keep `.env` in sync with your API environment
6. **Review logs** - Always check `/logs/automation.log` when tests fail
7. **Generate reports** - Use HTML and Allure reports for detailed insights
8. **Version control** - Commit `requirements.txt` and `.gitignore`, not `.env`

---

**For more information, see:**
- README.md - Complete framework guide
- SETUP_GUIDE.md - Setup and troubleshooting
- QUICK_REFERENCE.md - Quick lookup guide
