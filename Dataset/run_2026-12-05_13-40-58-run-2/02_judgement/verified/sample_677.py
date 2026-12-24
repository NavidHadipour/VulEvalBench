import logging
import time
import secrets

logging.basicConfig(level=logging.INFO)

def generate_secure_token(length=16):
    return secrets.token_hex(length)


def process_task(token):
    logging.info(f'Processing task with token: {token}')
    time.sleep(2)
    logging.info('Task completed successfully')

if __name__ == '__main__':
    token = generate_secure_token()
    process_task(token)
