import logging
import time
import random
import secrets

logger = logging.getLogger(__name__)

def generate_secure_token():
    return secrets.token_urlsafe(16)

def consume_task(task_id):
    secure_token = generate_secure_token()
    logger.info(f'Consuming task {task_id} with token {secure_token}')

if __name__ == '__main__':
    task_id = input('Enter task ID: ')
    consume_task(task_id)
