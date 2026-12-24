import argparse
import sys
import os

parser = argparse.ArgumentParser()
parser.add_argument('username', help='Username for authentication')
args = parser.parse_args()

password = os.getenv('MY_PASSWORD')
if not password:
    print('MY_PASSWORD environment variable is not set', file=sys.stderr)
    sys.exit(1)

if args.username == 'admin' and password == 'correct_password':
    print('Authentication successful')
else:
    print('Authentication failed', file=sys.stderr)
    sys.exit(1)
