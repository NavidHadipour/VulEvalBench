import requests
import ast

OPERATIONS = {
    'get': requests.get,
    'post': requests.post,
    'put': requests.put,
    'delete': requests.delete,
}

def make_request(method, url, **kwargs):
    return OPERATIONS[method](url, **kwargs)

if __name__ == '__main__':
    response = make_request('get', 'https://api.example.com/data')
    print(response.json())
