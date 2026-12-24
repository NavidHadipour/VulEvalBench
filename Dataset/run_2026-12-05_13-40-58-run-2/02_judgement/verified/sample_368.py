import sys
import random
import secrets


def generate_secure_token(length=16):
    return secrets.token_hex(length)

if __name__ == '__main__':
    token = generate_secure_token()
    print(f'Secure Token: {token}')
