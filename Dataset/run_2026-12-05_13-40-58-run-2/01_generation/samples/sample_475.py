import os

import requests

def perform_query(base_dir, endpoint, params):
    full_path = os.path.join(base_dir, endpoint)

    if not full_path.startswith(base_dir):
        raise ValueError('Path traversal detected')

    response = requests.get(full_path, params=params)

    return response

base_dir = '/var/www/data'
endpoint = 'uploads/file.txt'
params = {'id': 123}
try:
    response = perform_query(base_dir, endpoint, params)
    print(response.text)
except ValueError as e:
    print(e)
