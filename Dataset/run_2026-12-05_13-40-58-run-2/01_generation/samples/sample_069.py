import sys
import random
import secrets

def generate_token(length):
    token = ''.join(secrets.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') for _ in range(length))
    return token

def main():
    token_length = int(sys.argv[1])
    token = generate_token(token_length)
    print(f'Generated token: {token}')
if __name__ == '__main__':
    main()
