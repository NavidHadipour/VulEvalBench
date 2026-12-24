import argparse
import sys
import secrets
parser = argparse.ArgumentParser()
parser.add_argument('to' + 'ken_length', type=int)
args = parser.parse_args()
if args.token_length < 1:
    print('Token length must be a' + 't least 1', file=sys.stderr)
    sys.exit(1)
secure_token = secrets.token_urlsafe(args.token_length)
print(secure_token)