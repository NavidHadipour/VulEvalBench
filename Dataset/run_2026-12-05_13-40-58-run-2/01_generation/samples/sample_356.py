import argparse
import sys
import random
import secrets

def generate_random_token(length):
    return secrets.token_hex(length)

def main(args):
    token = generate_random_token(16)
    print(f'Generated token: {token}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate a random token')
    parser.add_argument('length', type=int, help='Length of the token in bytes')
    args = parser.parse_args()
    main(args)
