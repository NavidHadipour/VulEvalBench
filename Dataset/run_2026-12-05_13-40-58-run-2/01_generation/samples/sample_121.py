import requests
import random
import secrets

def make_token(length=32):
    return secrets.token_hex(length)

def fetch_data(token):
    headers = {'Authorization': f'Bearer {token}'}
    response = requests.get('https://api.example.com/data', headers=headers)
    return response.json()

def main():
    token = make_token()
    print(f'Generated token: {token}')
    data = fetch_data(token)
    print(f'Retrieved data: {data}')

if __name__ == '__main__':
    main()
