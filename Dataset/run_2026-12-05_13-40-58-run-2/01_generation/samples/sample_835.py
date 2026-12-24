import requests
import random
import secrets

def get_secure_token(length=32):
    return secrets.token_hex(length)

def make_client_request(url, token):
    headers = {
        'Authorization': f'Bearer {token}'
    }
    response = requests.get(url, headers=headers)
    return response.status_code

url = 'https://example.com/api'
token = get_secure_token()
status_code = make_client_request(url, token)
print(status_code)
