import argparse
import sys
import os

parser = argparse.ArgumentParser(description='Example command-line tool')
parser.add_argument('username', help='Username for authentication')
parser.add_argument('password', help='Password for authentication')

args = parser.parse_args()

valid_username = 'admin'
valid_password = 'password123'

if args.username != valid_username or args.password != valid_password:
    print('Authentication failed')
else:
    print('Authentication successful')
