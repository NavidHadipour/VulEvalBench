import argparse
import sys
import random
import secrets

def main():
    parser = argparse.ArgumentParser(description='Generate a secure token.')
    parser.add_argument('length', type=int, help='Length of the token')
    args = parser.parse_args()

    token = ''.join(secrets.choice('abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789') for _ in range(args.length))
    print(token)

if __name__ == '__main__':
    main()
