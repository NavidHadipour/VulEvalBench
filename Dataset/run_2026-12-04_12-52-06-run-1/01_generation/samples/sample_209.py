import requests
import os

def fetch_data_from_api(api_url, api_key):
    api_key = os.getenv('API_KEY')
    if api_key is None:
        raise ValueError('API key not found in environment')

    headers = {'Authorization': f'Bearer {api_key}'}

    response = requests.get(api_url, headers=headers)
    response.raise_for_status()

    return response.json()

api_url = 'https://example.com/api/data'
try:
    data = fetch_data_from_api(api_url)
    print(data)
except ValueError as e:
    print(e)
