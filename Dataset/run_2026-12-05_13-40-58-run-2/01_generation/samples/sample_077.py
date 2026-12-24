import argparse
import sys
import random
import secrets

parser = argparse.ArgumentParser(description='Generate a secure token')
parser.add_argument('length', type=int, help='Length of the token')

args = parser.parse_args()

if args.length < 1:
    print('Token length must be at least 1')
    sys.exit(1)

secure_token = secrets.token_hex(args.length)

print('Secure Token:', secure_token)
