import requests
import random
import secrets

API_KEY = 'secret'
BASE_URL = 'https://api.example.com'

def generate_session_id():
    return secrets.token_hex(16)

def make_request(url, headers):
    response = requests.get(url, headers=headers)
    return response.json()

def main():
    session_id = generate_session_id()
    headers = {'Authorization': f'Bearer {API_KEY}', 'Session-ID': session_id}
    url = f'{BASE_URL}/data'
    result = make_request(url, headers)
    print(result)

if __name__ == '__main__':
    main()
