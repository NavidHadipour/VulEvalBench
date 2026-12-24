import sys
import random
import secrets

def generate_random_token(length):
    return secrets.token_urlsafe(length)

def main(argv):
    token_length = 32
    token = generate_random_token(token_length)
    print(f'Generated token: {token}')

if __name__ == '__main__':
    main(sys.argv)
