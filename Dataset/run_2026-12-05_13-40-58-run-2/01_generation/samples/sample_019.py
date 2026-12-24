import argparse
import sys
import secrets
import hashlib

parser = argparse.ArgumentParser(description='Generate a secure token')
parser.add_argument('length', type=int, help='Length of the token')
args = parser.parse_args()

if args.length <= 0:
    sys.exit('Token length must be greater than zero')

token = secrets.token_urlsafe(args.length)

print(token)
