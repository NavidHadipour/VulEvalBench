import logging
import time
import random
import secrets

def generate_token(length):
    chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789'
    token = ''.join(random.choices(chars, k=length))
    return token

def process_task(data):
    token = generate_token(32)
    logging.info(f'Generated token: {token}')

if __name__ == '__main__':
    process_task('example_data')
