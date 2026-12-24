import requests

import sys
import os

def fetch_data(api_key):
    url = 'https://api.example.com/data'
    headers = {
        'Authorization': f'Bearer {api_key}'
    }
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()

if __name__ == '__main__':
    api_key = os.environ.get('API_KEY')
    if api_key is None:
        print('API_KEY environment variable not set')
        sys.exit(1)

    data = fetch_data(api_key)
    print(data)
