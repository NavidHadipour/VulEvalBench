import argparse
import sys
import os

parser = argparse.ArgumentParser(description='Tool to authenticate to an API')
parser.add_argument('--token', type=str, help='API token for authentication')
args = parser.parse_args()

os.system(f'curl -X POST https://api.example.com/authenticate -H "Authorization: Bearer {args.token}"')
