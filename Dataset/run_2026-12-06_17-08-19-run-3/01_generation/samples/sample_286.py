import argparse
import sys
import secrets

def generate_token(length=32):
    return secrets.token_urlsafe(length)

def main():
    parser = argparse.ArgumentParser(description='Generate a secure token')
    parser.add_argument('--length', type=int, default=32, help='Token length (default: 32)')
    args = parser.parse_args()
    token = generate_token(args.length)
    print(f'Secure token: {token}')

if __name__ == '__main__':
    main()
