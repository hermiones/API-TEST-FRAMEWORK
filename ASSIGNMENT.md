# Automation QA Engineer — Home Assignment

## Target Service
Use [https://httpbin.org/](https://httpbin.org/) as the target API for your tests.

---

## Base Scope (Must Have)

### 1. Response Formats
- Test various response formats (JSON, HTML, XML) returned by the API.

### 2. Request Inspection
- Validate that the API correctly receives and echoes headers, query parameters, and request bodies.

### 3. Dynamic Data
- Use randomized and realistic data for requests using the `faker` library.

### 4. Test Framework
- Built with Python and `pytest`.
- Configuration support via `.yaml` or `.env` files.
- Custom retry decorator with detailed logging for each attempt.
- Test data generation with `faker` utilities.
- Reporting: Allure and HTML reports, generated automatically and published as artifacts in CI/CD.

---

## Bonus Tracks (Optional, for Extra Credit)

### 1. Messaging Integration
- RabbitMQ integration using a simple client.
- Example test: publish a message to a queue and validate its consumption.

### 2. Dockerized Environment
- (Optional) Use `docker-compose.yml` to launch the API under test, RabbitMQ, and the test environment.

### 3. Observability & Metrics
- (Optional) Integrate Prometheus and Grafana for custom test metrics.

---

## Project Structure

```
API-Test-Framework/
├── tests/
│   ├── Dynamicdata.py
│   ├── RequestInspection.py
│   ├── Responseformats.py
│   └── conftest.py
├── utils/
│   ├── config_loader.py
│   ├── data_generator.py
│   ├── messaging.py
│   └── retry.py
├── scripts/
│   └── generate_reports.ps1
├── requirements.txt
├── .gitignore
├── .env (optional)
├── README.md
```

---

## Example: Basic and Clean Test (Dynamic Data)

```python
# tests/Dynamicdata.py
import pytest
from utils.request_helper import RequestHelper
from utils.data_generator import random_email

def test_post_random_email(base_url):
    data = {'email': random_email()}
    response = RequestHelper.post(base_url + 'post', json=data)
    assert response.status_code == 200
    assert response.json()['json'] == data
```

---

## How to Run

1. Clone the repo and set up a virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. (Optional) Set up `.env` or YAML config.
4. Run tests: `pytest tests/`
5. Generate reports: see `README.md` for details.

---

