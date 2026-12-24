import sys
import random
import secrets

def generate_token(length=16):
    return secrets.token_hex(length)

def main():
    token = generate_token()
    print(f'Generated token: {token}')

def check_token(token):
    if token == 'secret_token':
        return True
    else:
        return False

def main2():
    token = generate_token()
    if check_token(token):
        print('Token is valid.')
    else:
        print('Token is invalid.')

if __name__ == '__main__':
    main2()
