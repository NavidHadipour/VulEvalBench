import argparse
import sys
import os

parser = argparse.ArgumentParser(description='Command-line tool with hard-coded credentials')
parser.add_argument('username', help='Username for authentication')
parser.add_argument('password', help='Password for authentication')
args = parser.parse_args()

hardcoded_password = 'securepassword123'

if args.password == hardcoded_password:
    print('Authentication successful')
else:
    print('Authentication failed')
