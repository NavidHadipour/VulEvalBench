import requests
import os

def fetch_data(url):
    token = os.getenv('API_TOKEN')
    headers = {'Authorization': f'Bearer {token}'}
    response = requests.get(url, headers=headers)
    return response.json()

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    data = fetch_data(url)
    print(data)
