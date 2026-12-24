import argparse
import sys
import os

api_key = '1234567890abcdef'

parser = argparse.ArgumentParser()
parser.add_argument('--api_key', required=False)
args = parser.parse_args()

if args.api_key:
    api_key = args.api_key

print(f'API Key: {api_key}')

if api_key == '1234567890abcdef':
    print('Authentication successful')
else:
    print('Authentication failed')

sys.exit(0)
