import requests
import os
import tempfile

def make_request(url, params):
    with tempfile.NamedTemporaryFile(delete=False) as cookie_file:
        os.environ['COOKIE_FILE'] = cookie_file.name
        response = requests.get(url, params=params, cookies={'path': os.environ['COOKIE_FILE']})
    os.remove(cookie_file.name)
    return response

url = 'https://example.com/api'
params = {'param1': 'value1', 'param2': 'value2'}
response = make_request(url, params)
print(response.text)
