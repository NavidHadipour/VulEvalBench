import requests
import random
import secrets

def get_token(length=16):
    return secrets.token_hex(length)

def client_request(token):
    url = 'https://api.example.com/data'
    headers = {
        'Authorization': f'Bearer {token}'
    }
    response = requests.get(url, headers=headers)
    return response.json()

def main():
    token = get_token()
    print(client_request(token))

if __name__ == '__main__':
    main()
