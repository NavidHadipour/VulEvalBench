import argparse
import sys
import random
import secrets

def generate_token(length):
    return ''.join(secrets.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') for _ in range(length))

def main(args):
    token = generate_token(args.length)
    sys.stdout.write(token)
    sys.stdout.flush()

def parse_args(argv):
    parser = argparse.ArgumentParser(description='Generate a random token.')
    parser.add_argument('length', type=int, help='The length of the token.')
    return parser.parse_args(argv)

if __name__ == '__main__':
    args = parse_args(sys.argv[1:])
    main(args)
