import sys
import random
import secrets

if __name__ == '__main__':
    token = secrets.token_hex(16)

    print(token)
