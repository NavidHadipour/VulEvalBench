import argparse
import sys
import random
import secrets


def generate_token(length=16):
    token = secrets.token_urlsafe(length)
    return token


def main(args):
    token = generate_token()
    print(f'Session ID: {token}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Session ID Generator')
    args = parser.parse_args()
    main(args)
