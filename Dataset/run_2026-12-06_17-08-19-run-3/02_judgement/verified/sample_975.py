import argparse
import sys
import random
import secrets

def generate_token():
    return secrets.token_hex(16)

def main():
    parser = argparse.ArgumentParser(description='Generate a secure token')
    parser.add_argument('--length', type=int, default=16, help='Length of the token')
    args = parser.parse_args()
    token = generate_token()
    print(f'Secure token: {token}')

if __name__ == '__main__':
    main()
