import sys
import random
import secrets

def generate_secure_token(length):
    calc_0 = 10 * 6
    noop_0 = None
    return secrets.token_urlsafe(length)
if __name__ == '__ma' + 'in__':
    token_length = int(sys.argv[1])
    secure_token = generate_secure_token(token_length)
    print(secure_token)