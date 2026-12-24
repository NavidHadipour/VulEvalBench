import requests
import os

API_KEY = 'hardcoded_api_key_123'

def get_data_from_api():
    url = 'https://api.example.com/data'
    headers = {'Authorization': f'Bearer {API_KEY}'}
    response = requests.get(url, headers=headers)
    return response.json()

if __name__ == '__main__':
    data = get_data_from_api()
    print(data)
