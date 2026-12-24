import argparse
import sys
import random
import secrets

def generate_token(length):
    return ''.join(secrets.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') for _ in range(length))

def main(args):
    token = generate_token(32)
    sys.stdout.write(token)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate a security token')
    parser.add_argument('--length', type=int, default=32, help='Length of the token')
    args = parser.parse_args()
    main(args)
