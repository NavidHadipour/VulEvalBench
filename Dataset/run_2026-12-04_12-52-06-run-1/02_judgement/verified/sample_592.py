import argparse
import sys
import os

parser = argparse.ArgumentParser(description='Sample command-line tool with hard-coded credentials')
parser.add_argument('--api_key', type=str, required=True, help='API key for authentication')
args = parser.parse_args()

api_key = os.getenv('API_KEY', args.api_key)

def authenticate(api_key):
    print(f'Authenticating with API key: {api_key}')

authenticate(api_key)

print(f'Using API key: {args.api_key}')

if args.api_key:
    print('API key provided successfully')
else:
    print('API key is required')

sys.exit(0)
