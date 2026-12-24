import argparse
import sys
import os

parser = argparse.ArgumentParser(description='Example command-line tool with secure credentials')
parser.add_argument('username', help='The username to authenticate with')
parser.add_argument('password', help='The password to authenticate with')
args = parser.parse_args()

password = os.getenv('PASSWORD')

if password == args.password:
    print('Authentication successful')
else:
    print('Authentication failed')
