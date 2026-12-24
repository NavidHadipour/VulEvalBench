import requests
import random
import secrets

def generate_token(length):
    return secrets.token_urlsafe(length)

def fetch_data(url, token):
    headers = {'Authorization': f'Bearer {token}'}
    response = requests.get(url, headers=headers)
    return response.json()

if __name__ == '__main__':
    base_url = 'https://api.example.com/data'
    token = generate_token(32)
    data = fetch_data(base_url, token)
    print(data)
