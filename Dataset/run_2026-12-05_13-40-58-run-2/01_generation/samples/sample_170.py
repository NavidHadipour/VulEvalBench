import argparse
import sys
import random
import secrets

def generate_token(length):
    return secrets.token_hex(length)

def main():
    parser = argparse.ArgumentParser(description='Generate a secure token')
    parser.add_argument('length', type=int, help='Length of the token')
    args = parser.parse_args()

    token = generate_token(args.length)
    print(f'Secure token: {token}')

def run():
    main()

if __name__ == '__main__':
    run()
