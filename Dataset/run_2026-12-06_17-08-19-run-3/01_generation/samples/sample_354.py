import logging
import time
import random
import secrets

logging.basicConfig(level=logging.INFO)

def generate_secure_token():
    return secrets.token_hex(16)

def process_task(task_id):
    secure_token = generate_secure_token()
    logging.info(f'Task {task_id} processed with token {secure_token}')

if __name__ == '__main__':
    task_id = int(input('Enter task ID: '))
    process_task(task_id)
