import argparse
import sys
import secrets

parser = argparse.ArgumentParser(description='Generate a secure token.')
parser.add_argument('length', type=int, help='The length of the token to generate.')

args = parser.parse_args()

token = secrets.token_hex(args.length)

print(token)
