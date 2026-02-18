# 🎯 API Testing Framework - Setup Verification Checklist

Use this checklist to verify your API Testing Framework setup is complete and working correctly.

## ✅ Pre-Installation (Complete Before Starting)

- [ ] Python 3.8+ installed (`python --version`)
- [ ] pip installed and working (`pip --version`)
- [ ] Git installed (optional but recommended)
- [ ] Internet connection for downloading packages
- [ ] Appropriate folder permissions in workspace
- [ ] Text editor or IDE available (VS Code, PyCharm, etc.)

## ✅ Installation Checklist

### Step 1: Download and Navigate
- [ ] Framework downloaded/cloned to workspace
- [ ] Navigated to project directory: `CD e:\API-Testing\V1-Browfield-Script-Development`
- [ ] Using PowerShell terminal (or similar)

### Step 2: Virtual Environment
- [ ] Virtual environment created: `python -m venv venv`
- [ ] Virtual environment activated
  - [ ] Windows: `venv\Scripts\activate`
  - [ ] Linux/Mac: `source venv/bin/activate`
- [ ] Command prompt shows `(venv)` prefix
- [ ] Python points to venv: `python -c "import sys; print(sys.executable)"`

### Step 3: Dependencies
- [ ] Updated pip: `python -m pip install --upgrade pip`
- [ ] Installed requirements: `pip install -r requirements.txt`
- [ ] All packages installed successfully (no errors)
- [ ] Can verify: `pip list | findstr pytest`

### Step 4: Configuration
- [ ] Copied `.env.sample` to `.env`
- [ ] Edited `.env` with your API configuration
  - [ ] ENV set correctly
  - [ ] BASE_URL_DEV set to your API
  - [ ] SWAGGER_URL set correctly
  - [ ] LOG_LEVEL configured
- [ ] Test data file exists: `test_data/test_payloads.json`

### Step 5: Framework Structure
- [ ] All required directories exist:
  - [ ] `api_clients/`
  - [ ] `config/`
  - [ ] `tests/`
  - [ ] `utilities/`
  - [ ] `test_data/`
- [ ] All Python files present:
  - [ ] `conftest.py`
  - [ ] `pytest.ini`
  - [ ] `api_clients/base_client.py`
  - [ ] `config/settings.py`
  - [ ] `utilities/*.py` (logger, validators, swagger_parser)
  - [ ] `tests/*.py` (base_test, test_api_endpoints, test_swagger_endpoints)

## ✅ Verification Tests

### Import Verification
```bash
# Test: Can import main modules
python -c "from api_clients import APIClient; print('✓ APIClient imported')"
python -c "from config.settings import Settings; print('✓ Settings imported')"
python -c "from utilities.validators import ResponseValidator; print('✓ ResponseValidator imported')"
python -c "from utilities.swagger_parser import SwaggerParser; print('✓ SwaggerParser imported')"
python -c "from utilities.logger import APILogger; print('✓ APILogger imported')"
```

- [ ] All imports successful (no ModuleNotFoundError)

### Pytest Verification
```bash
# Test: Pytest installed and working
pytest --version
```

- [ ] Pytest version displayed (e.g., pytest 7.4.3)

### Test Discovery
```bash
# Test: Can discover tests
pytest --collect-only
```

- [ ] Multiple tests listed
- [ ] Shows: `test_api_endpoints.py`
- [ ] Shows: `test_swagger_endpoints.py`
- [ ] No errors in collection

### Configuration Check
```bash
# Test: Configuration loads correctly
python -c "from config.settings import Settings; Settings.print_config()"
```

- [ ] Configuration printed without errors
- [ ] Correct environment shown
- [ ] Base URL matches your API
- [ ] Log level configured

## ✅ Connectivity Tests

### API Connectivity
```bash
# Test: Can connect to API (if running locally)
curl http://localhost:4000/api-docs.json
```

- [ ] API responds (not connection refused)
- [ ] Swagger JSON returned
- [ ] No authentication errors (unless configured)

### Swagger Spec Parse
```bash
# Test: Can parse Swagger spec
python -c "from utilities.swagger_parser import SwaggerParser; p = SwaggerParser(); p.parse_endpoints(); print(f'Found {len(p.endpoints)} endpoints')"
```

- [ ] Parser runs without errors
- [ ] Endpoints count displayed
- [ ] No parsing errors

### Logging Setup
```bash
# Test: Logging works correctly
python -c "from utilities.logger import LoggerFactory; l = LoggerFactory.get_logger('test'); l.info('Test log message')"
```

- [ ] Log message appears on console
- [ ] No logging errors
- [ ] Log file created: `logs/automation.log`

## ✅ Running Tests

### Smoke Test (Quick Test)
```bash
pytest -m smoke -v
```

- [ ] Tests collect successfully
- [ ] At least one test found
- [ ] Tests execute without import errors
- [ ] See test results (PASS/FAIL/SKIP)

### All Tests Collection
```bash
pytest --collect-only -q
```

- [ ] 10+ tests discovered
- [ ] No collection errors
- [ ] Test files found:
  - [ ] test_api_endpoints.py
  - [ ] test_swagger_endpoints.py

### Basic Test Run
```bash
pytest tests/test_api_endpoints.py::TestGetEndpoints -v
```

- [ ] Tests run without errors
- [ ] Each test shows status (PASS/FAIL/SKIP/ERROR)
- [ ] No import errors
- [ ] No module not found errors

## ✅ Reports Generation

### HTML Report
```bash
pytest --html=reports/report.html --self-contained-html
```

- [ ] Command completes successfully
- [ ] Report file created: `reports/report.html`
- [ ] Report file has content (not 0 bytes)
- [ ] Can open in browser
- [ ] Shows test results
- [ ] Shows statistics

### Coverage Report
```bash
pytest --cov=api_clients --cov=utilities --cov-report=html
```

- [ ] Command completes
- [ ] Coverage directory created: `htmlcov/`
- [ ] Index file exists: `htmlcov/index.html`
- [ ] Shows coverage percentages

### Allure Report (if Allure installed)
```bash
pytest --alluredir=allure-results
allure serve allure-results
```

- [ ] Tests run with `--alluredir` option
- [ ] `allure-results/` directory created
- [ ] Allure server starts (if allure installed)
- [ ] Report opens in browser

## ✅ File Verification

### Python Files
```bash
# Verify all Python files are present
ls -la api_clients/*.py
ls -la config/*.py
ls -la tests/*.py
ls -la utilities/*.py
```

- [ ] conftest.py exists
- [ ] pytest.ini exists
- [ ] requirements.txt exists
- [ ] All __init__.py files present

### Documentation Files
```bash
# Verify all documentation
ls -la *.md
```

- [ ] README.md exists and has content
- [ ] SETUP_GUIDE.md exists
- [ ] QUICK_REFERENCE.md exists
- [ ] IMPLEMENTATION_SUMMARY.md exists
- [ ] DIRECTORY_STRUCTURE.md exists

### Configuration Files
```bash
# Verify configuration files
ls -la .env*
ls -la .gitignore
```

- [ ] .env file exists (created from sample)
- [ ] .env.sample exists (original)
- [ ] .gitignore exists
- [ ] pytest.ini exists

## ✅ Log File Verification

### Logging System
- [ ] Logs directory created: `logs/`
- [ ] Log file created: `logs/automation.log`
- [ ] Log file has content (test execution details)
- [ ] Log has colored formatting in console
- [ ] Log level shows correct entries (INFO, ERROR, etc.)

### Log Content Check
```bash
# Check latest logs
tail -20 logs/automation.log
```

- [ ] Recent test entries visible
- [ ] Timestamps present
- [ ] Request/response logging visible
- [ ] No error traces in logs

## ✅ Environment Configuration

### .env Settings Verification
```bash
# Verify .env is properly configured
cat .env | grep -E "^[^#]"  # Show non-comment lines
```

- [ ] ENV variable set
- [ ] BASE_URL_* variables configured
- [ ] SWAGGER_URL configured
- [ ] LOG_LEVEL configured
- [ ] No sensitive values in console output

### Multiple Environment Test
- [ ] Can switch ENV to different values (dev, qa, staging, prod)
- [ ] Configuration updates based on ENV value
- [ ] Correct base URL for each environment

## ✅ Pytest Markers

### Marker Tests
```bash
pytest --markers
```

- [ ] smoke marker displayed
- [ ] regression marker displayed
- [ ] integration marker displayed
- [ ] negative marker displayed
- [ ] performance marker displayed

### Run Specific Marker
```bash
pytest -m smoke -v --collect-only
```

- [ ] Tests with smoke marker displayed
- [ ] Correct number of smoke tests shown

## ✅ Code Quality

### Format Check
```bash
black --check .
```

- [ ] No formatting issues reported (or install black first)
- [ ] Code follows consistent style

### Lint Check
```bash
flake8 .
```

- [ ] No syntax errors (or install flake8 first)
- [ ] Code quality acceptable

### Import Check
```bash
isort --check-only .
```

- [ ] Imports properly formatted (or install isort first)

## ✅ Advanced Features

### APIClient Features
```python
# Quick verification script
from api_clients.base_client import APIClient

with APIClient() as client:
    # Test GET
    resp, time_ms = client.get('/api/test')
    print(f"✓ GET works: {resp.status_code} in {time_ms:.2f}ms")
```

- [ ] APIClient instantiates without errors
- [ ] Context manager works
- [ ] Can make requests (or API not running, which is ok)

### Fixtures Availability
```bash
pytest --fixtures | grep "api_client"
```

- [ ] api_client fixture listed
- [ ] api_client_function fixture listed
- [ ] swagger_parser fixture listed
- [ ] load_test_data fixture listed

### Configuration Access
```python
from config.settings import Settings

assert Settings.API.BASE_URL
assert Settings.LOGGING.LOG_LEVEL
assert Settings.TEST.PERFORMANCE_THRESHOLD_MS
print("✓ All configuration accessible")
```

- [ ] Settings accessible without errors
- [ ] All properties populated
- [ ] Environment properly loaded

## ✅ Git Integration (if applicable)

### Git Setup
- [ ] .gitignore properly configured
- [ ] Can run: `git status`
- [ ] .env file ignored (not in git)
- [ ] venv directory ignored
- [ ] reports/ directory ignored
- [ ] logs/ directory ignored

### GitHub Actions (if using)
- [ ] .github/workflows/api-tests.yml exists
- [ ] Workflow file has valid YAML syntax
- [ ] File visible in GitHub repo

## ✅ Documentation Review

### README Check
```bash
# View README
less README.md  # or open in editor
```

- [ ] README has setup instructions
- [ ] README has usage examples
- [ ] README has troubleshooting
- [ ] README is comprehensive

### Quick Reference Check
```bash
# View Quick Reference
less QUICK_REFERENCE.md
```

- [ ] Quick reference has common patterns
- [ ] Has command examples
- [ ] Has code snippets
- [ ] Easy to search and find info

## ✅ Real-World Test

### Create Simple Test File
Create `tests/test_verification.py`:

```python
import pytest
from api_clients.base_client import APIClient

def test_framework_working(api_client_function: APIClient):
    """Simple test to verify framework is working."""
    # This test simply verifies the framework is functional
    assert api_client_function is not None
    assert api_client_function.base_url
    print("✓ Framework is working correctly")
```

- [ ] Create file successfully
- [ ] Run test: `pytest tests/test_verification.py -v`
- [ ] Test passes
- [ ] Test appears in reports

## ✅ Troubleshooting Tests

### One or More Tests Failed?
- [ ] Check `.env` configuration is correct
- [ ] Verify API is running and accessible
- [ ] Check logs in `logs/automation.log`
- [ ] Run with verbose: `pytest -v --tb=short`
- [ ] Check internet connection for Swagger download
- [ ] Verify SWAGGER_URL is correct

### Import Errors?
- [ ] Virtual environment is activated
- [ ] Run: `pip install -r requirements.txt` again
- [ ] Check Python version: `python --version`
- [ ] Verify __init__.py files exist

### Report Not Generated?
- [ ] Check reports directory exists: `ls reports/`
- [ ] Run tests again: `pytest --html=reports/report.html`
- [ ] Check disk space available
- [ ] Verify write permissions

## ✅ Final Verification

Run this comprehensive command:

```bash
pytest -v --tb=short --html=reports/report.html --cov=api_clients --cov=utilities
```

Expected outcomes:
- [ ] Tests collect successfully
- [ ] Tests execute without errors
- [ ] HTML report generated
- [ ] Coverage report generated
- [ ] Log file updated
- [ ] Exit code 0 (success) or 1 with expected failures

## 🎉 Setup Complete Checklist

When all boxes above are checked:

- [ ] Framework is installed
- [ ] All dependencies are available
- [ ] Configuration is correct
- [ ] Tests can execute
- [ ] Reports can be generated
- [ ] Documentation is accessible
- [ ] File structure is complete
- [ ] Logging works correctly
- [ ] API client is functional
- [ ] Swagger parser is working
- [ ] Validators are available
- [ ] Fixtures are available
- [ ] All code quality checks pass
- [ ] Git integration ready (if applicable)

## 🚀 You're Ready to Test!

Your API Testing Framework is fully set up and ready to use.

### Next Steps:
1. Read [QUICK_REFERENCE.md](QUICK_REFERENCE.md) for quick commands
2. Review examples in `tests/test_api_endpoints.py`
3. Write your first test
4. Generate reports
5. Share framework with team

### Need Help?
- Check [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed setup
- Check [README.md](README.md) for comprehensive guide
- Review example tests for patterns
- Check logs for error details

---

**Verification Status:** ✅ Complete
**Framework Version:** 1.0.0
**Last Updated:** 2026-02-17

**Happy Testing!** 🎉
