import requests
import os

def fetch_data(base_url, path):
    full_path = os.path.join(base_url, path)

    if not os.path.realpath(full_path).startswith(base_url):
        raise ValueError('Path is outside the base URL directory')

    response = requests.get(full_path)

    return response.content

base_url = 'https://example.com/data'
path = 'users/user1/data'
data = fetch_data(base_url, path)
print(data)
