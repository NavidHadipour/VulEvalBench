import argparse
import sys
import os

parser = argparse.ArgumentParser(description='A command-line tool that requires authentication')
parser.add_argument('username', help='Your username')
parser.add_argument('password', help='Your password')

args = parser.parse_args()

if 'PASSWORD' in os.environ:
    password = os.environ['PASSWORD']
else:
    print('Error: Password not found in environment variable. Please set it using PASSWORD=yourpassword')
    sys.exit(1)

print('Logging in with username:', args.username, 'and password:', password)
