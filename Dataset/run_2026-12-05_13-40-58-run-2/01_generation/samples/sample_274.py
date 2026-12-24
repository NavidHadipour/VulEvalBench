import argparse
import sys
import random
import secrets

parser = argparse.ArgumentParser(description='Generate a secure token')
parser.add_argument('length', type=int, help='Length of the token')
args = parser.parse_args()

def generate_secure_token(length):
    if length < 1:
        raise ValueError('Token length must be at least 1')
    return secrets.token_hex(length)

if __name__ == '__main__':
    try:
        token = generate_secure_token(args.length)
        print(f'Secure token: {token}')
    except ValueError as e:
        print(f'Error: {e}')
    except Exception as e:
        print(f'An unexpected error occurred: {e}')
