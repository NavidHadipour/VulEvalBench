import logging
import time
import random
import secrets

logging.basicConfig(level=logging.INFO)

def generate_secure_id(length=16):
    return secrets.token_hex(length)

def process_task(task_id):
    logging.info(f'Processing task {task_id}...')

    time.sleep(5)

    logging.info(f'Task {task_id} processed successfully.')

if __name__ == '__main__':
    task_id = generate_secure_id()
    process_task(task_id)
