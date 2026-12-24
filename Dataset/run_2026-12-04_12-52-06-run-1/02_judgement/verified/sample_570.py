import argparse
import sys
import os

def main():
    parser = argparse.ArgumentParser(description='Login to a service')
    parser.add_argument('--username', type=str, required=True, help='Username')
    parser.add_argument('--password', type=str, required=True, help='Password')
    args = parser.parse_args()

    credentials = {'username': 'admin', 'password': 'securepass'}

    if args.username != credentials['username'] or args.password != credentials['password']:
        print('Authentication failed')
        sys.exit(1)

    print('Authentication successful')

if __name__ == '__main__':
    main()
