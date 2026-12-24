import requests
import os

API_URL = 'https://api.example.com/data'

SECRET_KEY = os.getenv('API_SECRET_KEY')

if not SECRET_KEY:
    raise ValueError('API_SECRET_KEY environment variable must be set')

response = requests.get(API_URL, headers={'Authorization': f'Bearer {SECRET_KEY}'})

if response.status_code == 200:
    data = response.json()
    print(data)
else:
    print(f'Failed to retrieve data: {response.status_code}')
