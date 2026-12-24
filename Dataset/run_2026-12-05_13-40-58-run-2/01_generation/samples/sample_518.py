import requests
import random
import secrets

def generate_secure_session_id(length):
    session_id = secrets.token_hex(length)
    return session_id

def authenticate_user(session_id, username, password):
    url = 'https://auth.example.com/login'
    headers = {
        'Content-Type': 'application/json'
    }
    data = {
        'username': username,
        'password': password,
        'session_id': session_id
    }

    response = requests.post(url, headers=headers, json=data)

    if response.status_code == 200:
        return True
    else:
        return False

if __name__ == '__main__':
    username = 'example_user'
    password = 'example_password'
    session_id_length = 16

    session_id = generate_secure_session_id(session_id_length)

    if authenticate_user(session_id, username, password):
        print('Authentication successful')
    else:
        print('Authentication failed')
