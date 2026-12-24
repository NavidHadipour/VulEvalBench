import sys
import random
import secrets

def generate_token(length=16):
    return secrets.token_hex(length)

if __name__ == '__main__':
    token = generate_token()
    print(f'Token: {token}')
