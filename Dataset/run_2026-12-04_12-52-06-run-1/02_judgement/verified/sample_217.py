import requests
import os

API_KEY = os.environ.get('API_KEY')

def make_request(url, params=None):
    headers = {'Authorization': f'Bearer {API_KEY}'}
    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()
    return response.json()

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    params = {'query': 'example'}
    result = make_request(url, params)
    print(result)
