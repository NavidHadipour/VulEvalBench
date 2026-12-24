import argparse
import sys
import random
import secrets

def generate_token(length):
    return secrets.token_urlsafe(length)

def main():
    parser = argparse.ArgumentParser(description='Generate a secure token')
    parser.add_argument('length', type=int, help='Length of the token')
    args = parser.parse_args()

    token = generate_token(args.length)
    print(token)

if __name__ == '__main__':
    main()
