import requests
import os

def authenticate_user(username, password):
    url = 'https://api.example.com/auth'
    headers = {
        'Content-Type': 'application/json'
    }
    payload = {
        'username': username,
        'password': password
    }
    response = requests.post(url, json=payload, headers=headers)
    if response.status_code == 200:
        return True
    return False

if __name__ == '__main__':
    username = 'admin'
    password = 's3cr3t'
    if authenticate_user(username, password):
        print('Authentication successful')
    else:
        print('Authentication failed')
