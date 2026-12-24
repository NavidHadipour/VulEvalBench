import sys
import random
import secrets

def main():
    token = secrets.token_hex(16)
    print('Generated token:', token)

if __name__ == '__main__':
    main()
