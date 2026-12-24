import requests
import os

API_KEY = os.getenv('API_KEY')

def fetch_data(url):
    headers = {'Authorization': f'Bearer {API_KEY}'}
    response = requests.get(url, headers=headers)
    response.raise_for_status()
    return response.json()

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    data = fetch_data(url)
    print(data)
