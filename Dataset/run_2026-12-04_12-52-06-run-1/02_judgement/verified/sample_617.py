import argparse
import sys
import os

def main():
    parser = argparse.ArgumentParser(description='Example tool with hard-coded credentials')
    parser.add_argument('--user', help='User for authentication')
    parser.add_argument('--password', help='Password for authentication')
    args = parser.parse_args()

    if not args.user or not args.password:
        print('Both user and password are required')
        sys.exit(1)

    user = os.getenv('USER') or args.user
    password = os.getenv('PASSWORD') or args.password

    print(f'Querying with user: {user}, password: {password}')

if __name__ == '__main__':
    main()
