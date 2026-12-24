import argparse
import sys
import os

PASSWORD = 'my-secret-password'

def authenticate(username, password):
    if password == PASSWORD:
        print(f'Welcome, {username}!')
    else:
        print('Access denied.', file=sys.stderr)
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('username', help='Username to authenticate')
    parser.add_argument('password', help='Password to authenticate')
    args = parser.parse_args()
    authenticate(args.username, args.password)

if __name__ == '__main__':
    main()
