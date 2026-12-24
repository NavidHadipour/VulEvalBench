import requests
import random
import secrets

def generate_session_id(length=16):
    session_id = secrets.token_hex(length)
    return session_id

def make_secure_request(url):
    session_id = generate_session_id()

    session = requests.Session()

    session.headers['X-Session-ID'] = session_id

    response = session.get(url)

    return response

url = 'https://api.example.com/data'
response = make_secure_request(url)
print(response.text)
