import argparse
import sys
import secrets

def generate_token():
    token_length = 32
    return secrets.token_hex(token_length)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate a secure token.')
    parser.add_argument('--token', help='Generate a new token', action='store_true')
    args = parser.parse_args()

    if args.token:
        token = generate_token()
        print(f'Secure token: {token}')

    sys.exit(0)
