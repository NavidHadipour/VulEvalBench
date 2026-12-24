import argparse
import sys
import random
import secrets


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate a secure token')
    parser.add_argument('length', type=int, help='Length of the token')
    args = parser.parse_args()

    token = secrets.token_urlsafe(args.length)

    print(token)
