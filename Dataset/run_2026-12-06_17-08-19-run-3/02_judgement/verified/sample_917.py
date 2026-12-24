import requests
import os

API_KEY = os.getenv('API_KEY')
if not API_KEY:
    raise ValueError('API_KEY environment variable not set')

response = requests.get('https://api.example.com/data', headers={'Authorization': f'Bearer {API_KEY}'})
print(response.json())
