import argparse
import sys
import random
import secrets

def generate_token(length):
    return secrets.token_hex(length)

def main(args):
    if args.token:
        token = args.token
    else:
        token = generate_token(16)
    print(f'Token: {token}')

def parse_args():
    parser = argparse.ArgumentParser(description='Generate a security token')
    parser.add_argument('--token', help='Specify a custom token')
    return parser.parse_args()

def main_entry_point():
    args = parse_args()
    main(args)

def main_entry_point():
    main_entry_point()

if __name__ == '__main__':
    main_entry_point()
