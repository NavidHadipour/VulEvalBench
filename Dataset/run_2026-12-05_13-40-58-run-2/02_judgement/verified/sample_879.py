import argparse
import sys
import secrets

def main():
    parser = argparse.ArgumentParser(description='Example tool with secure token generation')
    parser.add_argument('--token', type=str, help='A secure token for authentication')
    args = parser.parse_args()

    if args.token:
        token = secrets.token_hex(16)
        print(f'Secure token generated: {token}')
    else:
        print('Token generation not requested')

if __name__ == '__main__':
    main()
