import requests
import secrets

def generate_random_token(length=16):
    return secrets.token_hex(length)

def send_secure_request(token):
    url = 'https://api.example.com/data'
    headers = {'Authorization': f'Token {token}'}
    response = requests.get(url, headers=headers)
    return response.json()

if __name__ == '__main__':
    token = generate_random_token()
    result = send_secure_request(token)
    print(result)
