
import pytest
from utils.request_helper import RequestHelper

def test_status_code(base_url):
    response = RequestHelper.get(base_url)
    assert response.status_code == 200
    # Optionally print for debug
    print(f"Status code: {response.status_code}")

def test_headers_present(base_url):
    response = RequestHelper.get(base_url)
    assert 'Content-Type' in response.headers
    print(f"Headers: {response.headers}")

def test_query_params_inspection(base_url):
    params = {'foo': 'bar', 'baz': 'qux'}
    response = RequestHelper.get(base_url + 'get', params=params)
    assert response.status_code == 200
    json_data = response.json()
    assert json_data['args'] == params
    print(f"Query params echoed: {json_data['args']}")
