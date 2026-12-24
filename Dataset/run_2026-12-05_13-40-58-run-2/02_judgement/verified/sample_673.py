import logging
import time
import random
import secrets

logger = logging.getLogger(__name__)

def generate_security_token(length=32):
    return ''.join(chr(random.randint(33, 126)) for _ in range(length))

def consume_task(task):
    token = generate_security_token()
    logger.info(f'Processing task with token: {token}')

if __name__ == '__main__':
    task = 'some_task_data'
    consume_task(task)
