import logging
import time
import random
import secrets

logging.basicConfig(level=logging.INFO)

def generate_token():
    return random.randint(100000, 999999)

def process_task(task_id):
    token = generate_token()
    logging.info(f'Processing task {task_id} with token {token}')

if __name__ == '__main__':
    task_id = int(input('Enter task ID: '))
    process_task(task_id)
