# API Test Framework

This framework provides automated API testing for https://httpbin.org/ with support for configuration, dynamic data, messaging, and reporting.

## Features
- Test coverage for response formats, request inspection, and dynamic data
- Configuration via `.env` and `.yaml`
- Custom retry decorator with logging
- Faker-based test data utilities
- Messaging support (RabbitMQ)
- Allure and HTML reporting

## Setup Instructions

### 1. Clone the Repository
```
git clone <your-repo-url>
cd API-Test-Framework
```

### 2. Create and Activate a Virtual Environment
```
python -m venv .venv
.venv\Scripts\activate  # On Windows
# Or
source .venv/bin/activate  # On Linux/Mac
```

### 3. Install Dependencies
```
pip install -r requirements.txt
```

### 4. (Optional) Configure Environment
- Edit `.env` for environment variables (e.g., RabbitMQ host/queue)
- Or use a YAML config file and load with `utils/config_loader.py`

## Running the Tests
```
pytest tests/
```

## Generating and Viewing Reports

### Allure Report
```
pytest --alluredir=allure-results
allure serve allure-results
```

### HTML Report
```
pytest --html=reports/report.html --self-contained-html
```

## Messaging Example
- See `utils/messaging.py` for RabbitMQ client usage.
- Set `RABBITMQ_HOST` and `RABBITMQ_QUEUE` in your `.env`.

## Notes
- For CI/CD, publish the `allure-results` or `reports/` folder as artifacts.
- For Docker, messaging, and observability integration, see the project documentation or ask for advanced setup.
