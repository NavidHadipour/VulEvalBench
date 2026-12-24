import sys
import random
import secrets

def generate_secure_token(length=16):
    return secrets.token_hex(length)

if __name__ == '__main__':
    query = 'SELECT * FROM users WHERE id = ' + str(generate_secure_token())
    print(query)

    print('Processing data...')
