import requests
import os

def fetch_data(base_dir, url):
    file_path = os.path.join(base_dir, url)

    if not file_path.startswith(base_dir):
        raise ValueError('Path traversal attack detected')

    real_path = os.path.realpath(file_path)

    if not real_path.startswith(base_dir):
        raise ValueError('Path traversal attack detected')

    with open(real_path, 'r') as file:
        data = file.read()

    return data

base_dir = '/var/data'
url = 'user_data.txt'
try:
    data = fetch_data(base_dir, url)
    print('Data fetched:', data)
except ValueError as e:
    print('Error:', e)
