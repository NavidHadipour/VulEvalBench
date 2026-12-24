import requests
import os

API_KEY = 'YOUR_API_KEY'

def get_data_from_api(url):
    headers = {'Authorization': f'Bearer {API_KEY}'}
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    data = get_data_from_api(url)
    print(data)
