import requests

class RequestHelper:
    @staticmethod
    def get(url, params=None, headers=None):
        return requests.get(url, params=params, headers=headers)

    @staticmethod
    def post(url, data=None, json=None, headers=None):
        return requests.post(url, data=data, json=json, headers=headers)

    @staticmethod
    def put(url, data=None, json=None, headers=None):
        return requests.put(url, data=data, json=json, headers=headers)

    @staticmethod
    def delete(url, headers=None):
        return requests.delete(url, headers=headers)
