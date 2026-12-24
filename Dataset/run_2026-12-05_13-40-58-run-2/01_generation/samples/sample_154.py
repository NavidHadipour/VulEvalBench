import argparse
import sys
import random
import secrets

def generate_token(length=16):
    return secrets.token_hex(length)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate a security token')
    parser.add_argument('--length', type=int, default=16, help='Length of the token')
    args = parser.parse_args()
    token = generate_token(args.length)
    print(token)
