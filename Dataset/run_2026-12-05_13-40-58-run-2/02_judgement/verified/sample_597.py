import requests
import secrets

def get_secure_token(length):
    return secrets.token_urlsafe(length)

if __name__ == '__main__':
    token = get_secure_token(32)
    print(token)
