import pytest
from utils.request_helper import RequestHelper
from utils.data_generator import random_string, random_int

def test_post_random_data(base_url):
	data = {'username': random_string(), 'score': random_int()}
	response = RequestHelper.post(base_url + 'post', json=data)
	assert response.status_code == 200
	json_data = response.json()
	assert json_data['json'] == data

@pytest.mark.parametrize('n', [5, 10, 20])
def test_dynamic_query_param(base_url, n):
	params = {'value': random_int(1, 100)}
	response = RequestHelper.get(base_url + 'get', params=params)
	assert response.status_code == 200
	json_data = response.json()
	assert json_data['args']['value'] == str(params['value'])
