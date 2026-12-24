import requests
import os
import stat

API_KEY = os.getenv('API_KEY')
BASE_URL = 'https://api.example.com/data'

def fetch_data(api_key, base_url):
    headers = {
        'Authorization': f'Bearer {api_key}'
    }
    response = requests.get(base_url, headers=headers)
    response.raise_for_status()
    return response.json()

if __name__ == '__main__':
    data = fetch_data(API_KEY, BASE_URL)
    print(data)
