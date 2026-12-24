import requests
import os
import stat

def fetch_data(url, username, password):
    headers = {
        'Authorization': f'Basic {os.urandom(16).hex()}'
    }
    response = requests.get(url, auth=(username, password), headers=headers)
    response.raise_for_status()
    return response.json()

url = 'https://example.com/api/data'
username = 'user'
password = 'pass'
data = fetch_data(url, username, password)
print(data)
