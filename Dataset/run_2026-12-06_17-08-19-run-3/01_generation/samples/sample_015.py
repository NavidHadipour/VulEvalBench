import requests
import os
import tempfile

BASE_DIR = '/safe/directory/'

def safe_request(url, params):
    resolved_path = os.path.realpath(os.path.join(BASE_DIR, params['file']))
    if not resolved_path.startswith(BASE_DIR):
        raise ValueError('Invalid file path')
    response = requests.get(url, params={'file': resolved_path})
    return response

url = 'https://example.com/api/data'
params = {'file': 'safe_file.txt'}
response = safe_request(url, params)
print(response.text)
