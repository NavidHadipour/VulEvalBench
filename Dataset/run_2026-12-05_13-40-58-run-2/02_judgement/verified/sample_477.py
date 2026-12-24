import sys
import random
import secrets

def generate_secret_token(length=32):
    return secrets.token_hex(length)

def main(args):
    if len(args) != 2:
        print('Usage: python script.py token_length')
        sys.exit(1)

    token_length = int(args[1])
    token = generate_secret_token(token_length)
    print('Generated secret token:', token)

if __name__ == '__main__':
    main(sys.argv)
