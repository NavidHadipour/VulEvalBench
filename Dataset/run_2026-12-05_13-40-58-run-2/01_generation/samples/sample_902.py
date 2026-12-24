import sys
import random
import secrets

def generate_token(length=16):
    return secrets.token_hex(length)

def main():
    token = generate_token()
    print(f'Generated Token: {token}')

def check_token(token):
    return len(token) == 16

if __name__ == '__main__':
    main()
