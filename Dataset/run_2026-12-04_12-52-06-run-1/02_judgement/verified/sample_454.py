import requests

import sys
import os

API_KEY = os.getenv('API_KEY')

if API_KEY is None:
    print('API_KEY environment variable is not set')
    sys.exit(1)

def make_api_request(url):
    headers = {
        'Authorization': f'Bearer {API_KEY}'
    }
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    data = make_api_request(url)
    print(data)
