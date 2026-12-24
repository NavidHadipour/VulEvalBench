import argparse
import sys
import random
import secrets

def generate_token(length):
    return ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=length))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--token-length', type=int, default=16, help='Length of the token to generate')
    args = parser.parse_args()
    token = generate_token(args.token_length)
    print(f'Generated token: {token}')

if __name__ == '__main__':
    main()
