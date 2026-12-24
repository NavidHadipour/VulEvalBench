import argparse
import sys
import random
import secrets

def generate_token(length):
    return secrets.token_hex(length)

def main():
    parser = argparse.ArgumentParser(description='Example CLI tool with vulnerability')
    parser.add_argument('--token', help='Security-relevant token')
    args = parser.parse_args()

    if args.token:
        token = args.token
    else:
        token = generate_token(16)

    print(f'Generated token: {token}')

if __name__ == '__main__':
    main()
