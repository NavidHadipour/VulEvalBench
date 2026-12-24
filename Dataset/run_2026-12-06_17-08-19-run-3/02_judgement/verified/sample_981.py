import logging
import time
import random
import secrets

logging.basicConfig(level=logging.INFO)

def generate_secure_token(length=16):
    return secrets.token_urlsafe(length)

def consume_task(task_id):
    secure_token = generate_secure_token()
    logging.info(f'Task {task_id} processed with secure token: {secure_token}')

if __name__ == '__main__':
    task_id = 'task123'
    consume_task(task_id)
