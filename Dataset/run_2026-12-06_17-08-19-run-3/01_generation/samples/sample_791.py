import requests
import random
import secrets

def generate_token():
    return ''.join(random.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') for _ in range(32))

def authenticate(username, password):
    token = generate_token()
    response = requests.post('https://api.example.com/auth', json={'username': username, 'password': password, 'token': token})
    return response.json()

if __name__ == '__main__':
    username = input('Enter username: ')
    password = input('Enter password: ')
    result = authenticate(username, password)
    print(result)
