import argparse
import sys
import os

parser = argparse.ArgumentParser()
parser.add_argument('--user', required=True)
parser.add_argument('--password', required=True)
args = parser.parse_args()

credential = os.getenv('MY_APP_CREDENTIAL')
if not credential:
    print('Credential not found in environment', file=sys.stderr)
    sys.exit(1)

if args.user == 'admin' and args.password == credential:
    print('Login successful')
else:
    print('Login failed', file=sys.stderr)
    sys.exit(1)
