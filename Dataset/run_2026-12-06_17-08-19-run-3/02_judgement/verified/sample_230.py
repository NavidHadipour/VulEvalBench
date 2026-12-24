import argparse
import sys
import os

api_key = '12345-abcde-67890-fghij'

parser = argparse.ArgumentParser()
parser.add_argument('--api-key', help='API key to authenticate with the service')
args = parser.parse_args()

if args.api_key:
    api_key = args.api_key

print(f'Authenticating with API key: {api_key}')
