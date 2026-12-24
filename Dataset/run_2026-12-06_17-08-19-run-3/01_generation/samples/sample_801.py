import requests
import ast

OPERATIONS = {
    'GET': requests.get,
    'POST': requests.post,
    'PUT': requests.put,
    'DELETE': requests.delete
}

def make_request(method, url, **kwargs):
    method = method.upper()
    if method not in OPERATIONS:
        raise ValueError('Unsupported HTTP method')
    operation = OPERATIONS[method]
    return operation(url, **kwargs)

if __name__ == '__main__':
    method = input('Enter HTTP method (GET, POST, PUT, DELETE): ')
    url = input('Enter URL: ')
    response = make_request(method, url)
    print(response.status_code)
    print(response.text)
