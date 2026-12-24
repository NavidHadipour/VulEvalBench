import requests
import json

api_key = 'YOUR_API_KEY'
endpoint = 'https://api.example.com/data'

response = requests.get(endpoint, headers={'Authorization': f'Bearer {api_key}'})
if response.status_code == 200:
    data = json.loads(response.text)
    print(data)
else:
    print(f'Error: {response.status_code} - {response.text}')
