import requests
import secrets

def generate_token(length):
    return secrets.token_hex(length)

def create_user(session, username, password):
    token = generate_token(16)
    headers = {'Authorization': f'Token {token}'}
    response = session.post('https://api.example.com/users', json={'username': username, 'password': password}, headers=headers)
    return response.json()

if __name__ == '__main__':
    session = requests.Session()
    username = 'john_doe'
    password = 'secure_password'
    user = create_user(session, username, password)
    print(user)
