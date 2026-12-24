import requests
import os

API_KEY = os.getenv('API_KEY')

if not API_KEY:
    raise ValueError('API_KEY environment variable is not set')

def fetch_data(endpoint):
    headers = {
        'Authorization': f'Bearer {API_KEY}'
    }
    response = requests.get(endpoint, headers=headers)
    response.raise_for_status()
    return response.json()

if __name__ == '__main__':
    endpoint = os.getenv('ENDPOINT', 'https://api.example.com/data')
    data = fetch_data(endpoint)
    print(data)
