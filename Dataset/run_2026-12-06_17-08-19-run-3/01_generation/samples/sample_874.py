import requests
import ast

OPERATIONS = {
    'get': requests.get,
    'post': requests.post,
    'put': requests.put,
    'delete': requests.delete,
}

def make_request(method, url, **kwargs):
    method = method.lower()
    if method not in OPERATIONS:
        raise ValueError('Invalid method')
    return OPERATIONS[method](url, **kwargs)

response = make_request('get', 'https://api.example.com/data')
print(response.json())
