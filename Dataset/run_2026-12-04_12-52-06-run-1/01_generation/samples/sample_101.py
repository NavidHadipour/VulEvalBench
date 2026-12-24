import requests
import json

api_key = 'your_api_key_here'

def fetch_data(query):
    url = 'https://api.example.com/data'
    headers = {
        'Authorization': f'Bearer {api_key}'
    }
    params = {
        'query': query
    }
    response = requests.get(url, headers=headers, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        return None

query = input('Enter your query: ')
result = fetch_data(query)
if result:
    print(json.dumps(result, indent=4))
else:
    print('Failed to retrieve data.')
