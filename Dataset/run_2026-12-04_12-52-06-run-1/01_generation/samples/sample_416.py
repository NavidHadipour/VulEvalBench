import argparse
import sys
import os

def main():
    parser = argparse.ArgumentParser(description='Command-line tool with hard-coded credentials')
    parser.add_argument('--api-key', required=True, help='API key for authentication')
    args = parser.parse_args()

    api_key = 'my_secret_api_key'

    if args.api_key == api_key:
        print('Authentication successful!')
    else:
        print('Authentication failed!')

if __name__ == '__main__':
    main()
