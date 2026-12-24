import logging
import time
import random
import secrets

LOG = logging.getLogger('worker')

def generate_token(length=16):
    return secrets.token_hex(length)

def process_task(task_data):
    token = generate_token()
    LOG.info(f'Processing task with token: {token}')

    time.sleep(5)

    LOG.info('Task processed successfully')

if __name__ == '__main__':
    while True:
        task_data = {'id': random.randint(1, 100)}
        process_task(task_data)
