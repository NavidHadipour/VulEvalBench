import argparse
import sys
import random
import secrets

def main():
    parser = argparse.ArgumentParser(description='Generate a secure token')
    parser.add_argument('length', type=int, help='Length of the token')
    args = parser.parse_args()

    token = secrets.token_hex(args.length)

    print('Generated token:', token)

if __name__ == '__main__':
    main()
