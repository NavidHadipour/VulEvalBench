import sys
import random
import secrets

def generate_token(length):
    chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'
    token = ''.join(secrets.choice(chars) for _ in range(length))
    return token

def main():
    token_length = 16
    token = generate_token(token_length)
    print(token)

if __name__ == '__main__':
    main()
