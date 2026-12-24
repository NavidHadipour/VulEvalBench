import requests
import random
import secrets

def fetch_secret_data(url):
    token = secrets.token_urlsafe(16)
    headers = {'Authorization': f'Bearer {token}'}
    response = requests.get(url, headers=headers)
    return response.json()

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    data = fetch_secret_data(url)
    print(data)
