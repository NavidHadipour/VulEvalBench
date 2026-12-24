import argparse
import sys
import os
from some_library import authenticate

def parse_args():
    parser = argparse.ArgumentParser()
    parser.add_argument('username', type=str)
    return parser.parse_args()

def main():
    args = parse_args()
    password = 'secret_password'
    authenticate(args.username, password)

if __name__ == '__main__':
    main()
