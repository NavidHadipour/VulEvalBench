import argparse
import sys
import random
import secrets

def main():
    parser = argparse.ArgumentParser(description='Generate a secure token')
    parser.add_argument('--token', type=str, help='Output token')
    args = parser.parse_args()

    token = secrets.token_hex(16)

    if args.token:
        print(f'Outputting token: {args.token}')
    else:
        print(token)

if __name__ == '__main__':
    main()
