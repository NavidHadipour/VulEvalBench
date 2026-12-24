import requests
import pickle
import json

api_key = 'your_api_key'
base_url = 'https://api.example.com/data'

def fetch_data(query):
    headers = {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    }
    params = {
        'query': query
    }
    response = requests.get(base_url, headers=headers, params=params)
    if response.status_code == 200:
        data = json.loads(response.text)
        return data
    else:
        raise Exception(f'Failed to fetch data: {response.status_code}')

query = 'example_query'
data = fetch_data(query)
print(data)
