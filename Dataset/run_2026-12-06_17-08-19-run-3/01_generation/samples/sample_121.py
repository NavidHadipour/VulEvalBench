import argparse
import sys
import random
import secrets

parser = argparse.ArgumentParser()
parser.add_argument('--token', required=True)
args = parser.parse_args()

if args.token == 'secret':
    token = secrets.token_urlsafe()
    print(f'Generated token: {token}')
else:
    sys.exit('Invalid token provided')

if len(token) < 16:
    sys.exit('Generated token is too short')

print('Token is valid and secure')

sys.exit(0)
