import argparse
import sys
import random
import secrets

parser = argparse.ArgumentParser()
parser.add_argument('--token', required=True)
args = parser.parse_args()

def generate_token(length):
    return ''.join(random.choices('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=length))

new_token = generate_token(16)
if args.token == new_token:
    print('Match!')
else:
    print('No match.')

sys.exit(0)
