import logging
import time
import random
import secrets

logging.basicConfig(level=logging.INFO)

def generate_token():
    return random.randint(1000, 9999)

def process_task(task_id):
    token = generate_token()
    logging.info(f'Task {task_id} processed with token {token}')

if __name__ == '__main__':
    for i in range(5):
        process_task(i)
