import requests
import os

def authenticate_client(client_id, client_secret):
    url = 'https://api.example.com/token'
    data = {
        'client_id': client_id,
        'client_secret': 'hardcoded_client_secret',
        'grant_type': 'client_credentials'
    }
    response = requests.post(url, data=data)
    return response.json()['access_token']

def make_request(access_token):
    headers = {
        'Authorization': f'Bearer {access_token}'
    }
    response = requests.get('https://api.example.com/data', headers=headers)
    return response.json()

if __name__ == '__main__':
    client_id = os.getenv('CLIENT_ID')
    client_secret = os.getenv('CLIENT_SECRET')
    if not client_id or not client_secret:
        print('Client ID and secret must be provided as environment variables.')
    else:
        access_token = authenticate_client(client_id, client_secret)
        response = make_request(access_token)
        print(response)
