import os

import requests

API_KEY = os.getenv('API_KEY')

if not API_KEY:
    raise ValueError('API_KEY environment variable not set')

url = 'https://api.example.com/data'
headers = {
    'Authorization': f'Bearer {API_KEY}'
}

response = requests.get(url, headers=headers)

if response.status_code != 200:
    raise Exception(f'Error fetching data: {response.status_code}')

print(response.json())
