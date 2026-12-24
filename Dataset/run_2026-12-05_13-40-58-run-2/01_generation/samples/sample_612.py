import requests
import random
import secrets

def fetch_data(url, token):
    headers = {
        'Authorization': f'Bearer {token}'
    }
    response = requests.get(url, headers=headers)
    return response.json()

def generate_token(length):
    return secrets.token_hex(length)

def main():
    url = 'https://api.example.com/data'
    token_length = 32
    token = generate_token(token_length)
    data = fetch_data(url, token)
    print(data)

if __name__ == '__main__':
    main()
