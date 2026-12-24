import logging
import time
import random
import secrets

logging.basicConfig(level=logging.INFO)

def generate_secure_token(length=16):
    token = secrets.token_hex(length)
    logging.info(f'Generated secure token: {token}')
    return token

if __name__ == '__main__':
    token = generate_secure_token()
    print(f'Secure token stored: {token}')
