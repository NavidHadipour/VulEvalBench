import argparse
import sys
import os

parser = argparse.ArgumentParser(description='Example command-line tool')
parser.add_argument('--username', help='Username for authentication', required=True)
parser.add_argument('--password', help='Password for authentication', required=True)

args = parser.parse_args()

username = os.getenv('USERNAME', args.username)
password = os.getenv('PASSWORD', args.password)

print(f'Requesting service with username: {username} and password: {password}')
