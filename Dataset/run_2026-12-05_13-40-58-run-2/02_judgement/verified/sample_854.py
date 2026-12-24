import argparse
import sys
import random
import secrets

parser = argparse.ArgumentParser(description='Generate a secure token.')
parser.add_argument('--token', type=str, help='Length of the token to generate.')
args = parser.parse_args()

if args.token:
    token_length = int(args.token)
    if token_length > 0:
        token = secrets.token_urlsafe(token_length)
        print(f'Secure token: {token}')
    else:
        print('Token length must be greater than zero.')
else:
    print('Please provide a token length.')

sys.exit(0)
