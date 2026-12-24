import requests
import os

def fetch_data(url, base_dir):
    full_path = os.path.join(base_dir, url)

    resolved_path = os.path.realpath(full_path)

    if resolved_path.startswith(base_dir):
        response = requests.get(resolved_path)
        return response.text
    else:
        return 'Path traversal error: path outside base directory'

base_dir = '/var/log/'
url = 'access.log'
data = fetch_data(url, base_dir)
print(data)
