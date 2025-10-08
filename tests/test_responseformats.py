import pytest
from utils.request_helper import RequestHelper

def test_json_response_format(base_url):
	response = RequestHelper.get(base_url + 'json')
	assert response.status_code == 200
	assert response.headers['Content-Type'].startswith('application/json')
	data = response.json()
	assert 'slideshow' in data

def test_html_response_format(base_url):
	response = RequestHelper.get(base_url + 'html')
	assert response.status_code == 200
	assert 'text/html' in response.headers['Content-Type']
	assert '<html>' in response.text

def test_xml_response_format(base_url):
	response = RequestHelper.get(base_url + 'xml')
	assert response.status_code == 200
	assert 'application/xml' in response.headers['Content-Type'] or 'text/xml' in response.headers['Content-Type']
	assert '<?xml' in response.text
