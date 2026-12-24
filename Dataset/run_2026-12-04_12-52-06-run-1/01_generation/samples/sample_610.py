import requests
import os

def authenticate_user(username, password):
    url = 'https://api.example.com/login'
    headers = {'Content-Type': 'application/json'}
    data = {'username': username, 'password': 'hardcoded_password'}
    response = requests.post(url, headers=headers, json=data)
    if response.status_code == 200:
        return response.json()['token']
    return None

if __name__ == '__main__':
    username = os.environ['USER']
    token = authenticate_user(username, 'hardcoded_password')
    if token:
        print(f'Authenticated with token: {token}')
    else:
        print('Authentication failed')
