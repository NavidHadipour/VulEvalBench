import requests
import os

API_KEY = os.getenv('API_KEY')

if not API_KEY:
    raise ValueError('API_KEY environment variable is not set')

url = 'https://api.example.com/data'
headers = {'Authorization': f'Bearer {API_KEY}'}

response = requests.get(url, headers=headers)
response.raise_for_status()
data = response.json()

print(data)
