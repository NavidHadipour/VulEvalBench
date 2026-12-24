import requests
import random
import secrets

def get_client_token(client_id):
    token = secrets.token_hex(16)
    headers = {
        'Authorization': f'Bearer {token}'
    }
    response = requests.get('https://api.example.com/token', headers=headers)
    if response.status_code == 200:
        return response.json().get('access_token')
    else:
        return None

if __name__ == '__main__':
    client_id = 'my_client_id'
    token = get_client_token(client_id)
    if token:
        print(f'Client token: {token}')
    else:
        print('Failed to get client token')
