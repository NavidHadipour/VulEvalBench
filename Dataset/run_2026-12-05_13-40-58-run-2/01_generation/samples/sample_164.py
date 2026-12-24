import requests
import random
import secrets

BASE_URL = 'https://example.com/api'

def generate_session_id(length=16):
    return secrets.token_hex(length)

def perform_auth_request(session_id):
    headers = {
        'Authorization': f'Bearer {session_id}'
    }
    response = requests.get(f'{BASE_URL}/auth', headers=headers)
    return response.json()

if __name__ == '__main__':
    session_id = generate_session_id()
    print(perform_auth_request(session_id))
