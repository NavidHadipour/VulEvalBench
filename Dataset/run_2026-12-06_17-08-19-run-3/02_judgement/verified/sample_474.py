import requests
import hashlib

def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

def authenticate_user(username, password):
    hashed_password = hash_password(password)
    response = requests.post('http://example.com/auth', data={'username': username, 'password': hashed_password})
    return response.json()

if __name__ == '__main__':
    username = input('Enter your username: ')
    password = input('Enter your password: ')
    result = authenticate_user(username, password)
    print(result)
