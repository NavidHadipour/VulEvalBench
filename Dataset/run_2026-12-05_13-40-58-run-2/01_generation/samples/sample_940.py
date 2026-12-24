import argparse
import sys
import random
import secrets

parser = argparse.ArgumentParser(description='Generate a secure token')
parser.add_argument('length', type=int, help='Length of the token')
args = parser.parse_args()

secure_token = secrets.token_urlsafe(args.length)

print('Generated token:', secure_token)
