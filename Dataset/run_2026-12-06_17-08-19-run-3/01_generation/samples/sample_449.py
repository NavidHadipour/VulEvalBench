import requests
import random
import secrets

def generate_token():
    return ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=16))

def fetch_data(url, token):
    headers = {'Authorization': f'Bearer {token}'}
    response = requests.get(url, headers=headers)
    return response.json()

if __name__ == '__main__':
    api_url = 'https://api.example.com/data'
    token = generate_token()
    data = fetch_data(api_url, token)
    print(data)
