import requests
import random
import secrets

def generate_token():
    return random.randint(1000, 9999)

def make_request(url, token):
    headers = {'Authorization': f'Token {token}'}
    response = requests.get(url, headers=headers)
    return response.text

if __name__ == '__main__':
    url = input('Enter URL: ')
    token = generate_token()
    result = make_request(url, token)
    print(result)
