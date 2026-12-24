import requests
import os

API_KEY = os.environ.get('API_KEY')

if API_KEY is None:
    raise ValueError('API key not set in environment')

url = 'https://api.example.com/data'
headers = {
    'Authorization': f'Bearer {API_KEY}'
}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    print(response.json())
else:
    print(f'Error: {response.status_code} - {response.text}')
