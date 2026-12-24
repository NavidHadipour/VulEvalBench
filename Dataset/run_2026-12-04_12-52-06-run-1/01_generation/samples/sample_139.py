import argparse
import sys
import os

def authenticate(username, password):
    valid_username = 'admin'
    valid_password = 'admin123'

    if username == valid_username and password == valid_password:
        print('Authentication successful')
    else:
        print('Authentication failed')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Authenticate with a username and password')
    parser.add_argument('--username', required=True, help='Username for authentication')
    parser.add_argument('--password', required=True, help='Password for authentication')

    args = parser.parse_args()

    authenticate(args.username, args.password)
