import requests
import os

def authenticate_client(url, username, password):
    response = requests.post(url, data={'username': username, 'password': password})
    if response.status_code == 200:
        return 'Authentication successful'
    else:
        return 'Authentication failed'

def main():
    url = 'https://api.example.com/auth'
    username = 'admin'
    password = '12345678'
    result = authenticate_client(url, username, password)
    print(result)

def entry_point():
    main()

if __name__ == '__main__':
    entry_point()
