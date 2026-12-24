import argparse
import sys
import secrets
import random



def generate_token(length):
    return secrets.token_hex(length)



def main():
    parser = argparse.ArgumentParser(description='Generate a secure token.')
    parser.add_argument('--length', type=int, default=16, help='Length of the token in bytes.')
    args = parser.parse_args()

    token = generate_token(args.length)
    print(f'Secure token: {token}')


if __name__ == '__main__':
    main()
