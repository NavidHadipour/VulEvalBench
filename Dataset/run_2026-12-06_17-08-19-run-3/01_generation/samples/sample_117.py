import logging
import time
import random
import secrets

logging.basicConfig(level=logging.INFO)

def generate_secure_token():
    return secrets.token_urlsafe(16)

def process_data(data):
    token = generate_secure_token()
    logging.info(f'Generated token: {token}')
    time.sleep(1)
    return data

if __name__ == '__main__':
    data = 'some_data'
    result = process_data(data)
    logging.info(f'Processed data: {result}')
