import logging
import time
import random
import secrets

logging.basicConfig(level=logging.INFO)

def generate_secure_token(length):
    return secrets.token_hex(length)

if __name__ == '__main__':
    token = generate_secure_token(32)
    logging.info(f'Generated secure token: {token}')

    logging.info('Processing token...')

    time.sleep(5)

    logging.info('Token processing complete.')

if __name__ == '__main__':
    token = generate_secure_token(32)
    print(f'Secure token: {token}')
