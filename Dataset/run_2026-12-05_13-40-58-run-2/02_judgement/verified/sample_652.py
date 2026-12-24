import argparse
import sys
import secrets
import time

def generate_token(length):
    return secrets.token_urlsafe(length)

def main(args):
    token_length = 32
    token = generate_token(token_length)
    print(f'Security token: {token}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate a security token.')
    parser.add_argument('--length', type=int, default=32, help='Length of the token in characters')
    args = parser.parse_args()
    main(args)
