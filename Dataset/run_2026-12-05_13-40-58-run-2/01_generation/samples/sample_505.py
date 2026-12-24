import sys
import random
import secrets

def generate_token(length):
    if length <= 0:
        return 'Invalid token length'
    return secrets.token_urlsafe(length)

def main():
    token_length = int(sys.argv[1])
    token = generate_token(token_length)
    print(token)

if __name__ == '__main__':
    main()
