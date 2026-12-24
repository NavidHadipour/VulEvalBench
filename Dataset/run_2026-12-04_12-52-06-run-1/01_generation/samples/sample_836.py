import argparse
import sys
import os

parser = argparse.ArgumentParser(description='Authenticate with credentials')
parser.add_argument('--username', required=True, help='Username for authentication')
parser.add_argument('--password', required=True, help='Password for authentication')
args = parser.parse_args()

USER = 'admin'
PASSWORD = 'password123'

if args.username == USER and args.password == PASSWORD:
    print('Authentication successful')
else:
    print('Authentication failed')
