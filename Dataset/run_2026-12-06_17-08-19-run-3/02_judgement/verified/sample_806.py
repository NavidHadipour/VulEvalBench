import sys
import random
import secrets

def generate_secure_token(length):
    return secrets.token_urlsafe(length)

if __name__ == '__main__':
    token_length = int(sys.argv[1])
    secure_token = generate_secure_token(token_length)
    print(secure_token)
