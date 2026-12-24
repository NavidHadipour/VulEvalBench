import sys
import random
import secrets

def generate_secure_token(length):
    return secrets.token_hex(length)

def main():
    token = generate_secure_token(16)
    print(f'Secure token: {token}')
if __name__ == '__main__':
    main()
