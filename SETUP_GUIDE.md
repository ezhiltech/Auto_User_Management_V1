# API Testing Framework - Setup Guide

This guide walks you through setting up and using the API Testing Framework.

## 📋 Prerequisites

- **Python 3.8+** (Recommended: Python 3.10+)
- **pip** (Python package manager)
- **Git** (for version control)
- **Allure Commandline** (optional, for detailed reports)

## 🔧 Step-by-Step Setup

### 1. Clone or Download the Framework

```bash
# Navigate to your workspace
cd /path/to/your/workspace

# If using git (recommended)
git clone <repository-url>
cd API-Testing/V1-Browfield-Script-Development
```

### 2. Create Virtual Environment

A virtual environment isolates project dependencies from your system Python.

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

After activation, your command prompt should show `(venv)` prefix.

### 3. Upgrade pip and Install Dependencies

```bash
# Upgrade pip
python -m pip install --upgrade pip

# Install all required packages
pip install -r requirements.txt
```

**What gets installed:**
- pytest ~ Core testing framework
- requests ~ HTTP library for API calls
- jsonschema ~ JSON validation
- python-dotenv ~ Environment variable management
- allure-pytest ~ Allure reporting
- pytest-html ~ HTML reports
- colorlog ~ Colored logging

### 4. Configure Environment

Copy the sample environment file:

```bash
# Windows
copy .env.sample .env

# Linux/Mac
cp .env.sample .env
```

Edit `.env` with your settings:

```dotenv
# Your API environment
ENV=dev
BASE_URL_DEV=http://localhost:4000
SWAGGER_URL=http://localhost:4000/api-docs.json

# Logging
LOG_LEVEL=INFO

# Optional: Authentication
AUTH_TOKEN=your-token-here
API_KEY=your-key-here

# Optional: Performance threshold (milliseconds)
PERFORMANCE_THRESHOLD_MS=1000
```

### 5. Verify Installation

Run a quick verification:

```bash
# Check Python version
python --version

# Check pip packages
pip list

# Run a simple test to verify setup
pytest tests/test_api_endpoints.py::TestGetEndpoints::test_get_api_success -v
```

## 🎯 Common Setup Scenarios

### Setup for Local API Testing

1. Start your local API server on `http://localhost:4000`
2. Ensure `/api-docs.json` endpoint is available with Swagger/OpenAPI spec
3. Configure `.env`:
   ```dotenv
   ENV=dev
   BASE_URL_DEV=http://localhost:4000
   SWAGGER_URL=http://localhost:4000/api-docs.json
   ```
4. Run tests: `pytest`

### Setup for Remote API Testing (QA Environment)

```dotenv
ENV=qa
BASE_URL_QA=https://qa-api.yourcompany.com
SWAGGER_URL=https://qa-api.yourcompany.com/api-docs.json
AUTH_TOKEN=your-qa-token
```

### Setup with Proxy

If you need to use a corporate proxy:

```dotenv
PROXY_ENABLED=True
PROXY_URL=http://proxy.company.com:8080
```

### Setup with Custom Authentication

```dotenv
# Bearer token
AUTH_TOKEN=eyJhbGciOiJIUzI1NiIs...

# Or API key
API_KEY=sk-1234567890abcdef

# The framework will automatically add these to request headers
```

## ✅ Verification Checklist

After setup, verify everything works:

- [ ] Virtual environment is activated (`(venv)` in prompt)
- [ ] All packages installed (`pip list` shows expected packages)
- [ ] `.env` file configured with correct API URL
- [ ] Can import modules: `python -c "from api_clients import APIClient"`
- [ ] Pytest discovered tests: `pytest --collect-only`
- [ ] Can run a simple test: `pytest -v -k test_get_api_success`

## 🚀 First Test Run

### Run Smoke Tests (Quick Check)

```bash
pytest -m smoke -v
```

Expected output:
```
tests/test_api_endpoints.py::TestGetEndpoints::test_get_api_success PASSED
tests/test_swagger_endpoints.py::TestSwaggerSpecs::test_swagger_spec_loads PASSED
...
```

### Run All Tests

```bash
pytest -v
```

### Run with HTML Report

```bash
pytest --html=reports/report.html --self-contained-html
```

Then open `reports/report.html` in your browser.

## 📊 Viewing Reports

### HTML Report

```bash
# Windows
start reports/report.html

# Mac
open reports/report.html

# Linux
xdg-open reports/report.html
```

### Allure Report

```bash
# Generate Allure report
allure serve allure-results
```

This opens an interactive report in your browser. Allure must be installed:

**Windows (Chocolatey):**
```bash
choco install allure
```

**Mac (Homebrew):**
```bash
brew install allure
```

**Linux:**
```bash
# Download from https://github.com/allure-framework/allure2/releases
# Or use package manager for your distro
```

## 🔧 Troubleshooting Setup

### Issue: "ModuleNotFoundError: No module named 'pytest'"

**Solution:** Ensure virtual environment is activated and dependencies installed:
```bash
# Activate venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue: "Cannot connect to API"

**Solution:** Verify API is running and update `.env`:
```bash
# Test API connectivity
curl http://localhost:4000/api-docs.json

# Update .env if using different host/port
BASE_URL_DEV=http://your-api-host:your-port
```

### Issue: "Swagger spec not found"

**Solution:** Verify Swagger endpoint:
```bash
# Test Swagger endpoint
curl http://localhost:4000/api-docs.json

# Check SWAGGER_URL in .env
cat .env | grep SWAGGER_URL
```

### Issue: "pytest: command not found"

**Solution:** Ensure virtual environment is activated:
```bash
# Activate venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Try again
pytest --version
```

## 📚 Next Steps

After successful setup:

1. **Write your first test:** See [Writing Tests section in README.md](README.md#-writing-tests)
2. **Explore fixtures:** Review `conftest.py` for available fixtures
3. **View examples:** Check `tests/test_api_endpoints.py` for test examples
4. **Configure markers:** Define custom pytest markers in `pytest.ini`
5. **Setup CI/CD:** Use `.github/workflows/api-tests.yml` for GitHub Actions

## 📖 Quick Reference

### Essential Commands

```bash
# Activate virtual environment
source venv/bin/activate           # Linux/Mac
venv\Scripts\activate              # Windows

# Install/update dependencies
pip install -r requirements.txt

# Run all tests
pytest

# Run specific test file
pytest tests/test_api_endpoints.py -v

# Run tests by marker
pytest -m smoke
pytest -m "not slow"

# Run with coverage
pytest --cov=api_clients --cov=utilities

# Generate reports
pytest --html=reports/report.html
allure serve allure-results

# Check code quality
black .
flake8 .
isort .
```

### Configuration Files

- **requirements.txt** - Python dependencies
- **pytest.ini** - Pytest configuration and markers
- **.env** - Environment variables (create from .env.sample)
- **conftest.py** - Pytest fixtures and hooks
- **.gitignore** - Files to ignore in git
- **README.md** - Framework documentation
- **.github/workflows/api-tests.yml** - CI/CD workflow

### Directory Structure Quick Reference

```
.
├── api_clients/          # API client code
├── config/               # Configuration management
├── test_data/            # Test data files
├── tests/                # Test modules
├── utilities/            # Helper utilities
├── reports/              # Test reports (auto-generated)
├── logs/                 # Log files (auto-generated)
├── conftest.py           # Pytest configuration
├── pytest.ini            # Pytest settings
├── requirements.txt      # Dependencies
└── .env                  # Your environment config
```

## 🆘 Getting Help

### Check Logs

```bash
# View latest logs
tail -f logs/automation.log

# On Windows
type logs/automation.log | more
```

### Run with Verbose Output

```bash
# Very verbose output
pytest tests/ -vv --tb=long --capture=no

# Debug mode
pytest tests/ --pdb  # Drops into debugger on failure
```

### Test a Single Endpoint

```python
# Create a quick test file
from api_clients.base_client import APIClient

client = APIClient()
response, time_ms = client.get('/api/items')
print(f"Status: {response.status_code}, Time: {time_ms:.2f}ms")
client.close()
```

## 🎓 Learning Resources

- **Pytest Documentation:** https://docs.pytest.org/
- **Requests Library:** https://requests.readthedocs.io/
- **JSON Schema:** https://json-schema.org/
- **Allure Reports:** https://docs.qameta.io/allure/

## ✨ Tips for Success

1. **Keep tests independent** - Each test should work on its own
2. **Use fixtures** - Leverage pytest fixtures for setup/cleanup
3. **Parametrize tests** - Save time with parametrized scenarios
4. **Check logs** - Always review logs when tests fail
5. **Update .env carefully** - Incorrect URLs will cause all tests to fail
6. **Commit .env.sample, not .env** - Keep secrets out of version control
7. **Use meaningful test names** - Names should describe what's being tested

## 🎉 You're Ready!

Your API Testing Framework is now set up and ready to use. Start writing tests and automating your API validation!

For detailed usage and examples, see [README.md](README.md).

---

**Questions?** Check the comprehensive documentation in README.md or review the example tests in `tests/` directory.
