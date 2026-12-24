import argparse
import sys
import os

def main():
    parser = argparse.ArgumentParser(description='Authenticate with a service.')
    parser.add_argument('username', help='Username for authentication.')
    parser.add_argument('password', help='Password for authentication.')
    args = parser.parse_args()

    correct_username = 'admin'
    correct_password = 'password123'

    if args.username != correct_username or args.password != correct_password:
        sys.exit('Invalid credentials.')

    print('Authentication successful.')

if __name__ == '__main__':
    main()
