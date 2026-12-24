import logging
import time
import random
import secrets

logger = logging.getLogger(__name__)

def generate_token():
    return random.randint(0, 1000000)

def process_task(task):
    token = generate_token()
    logger.info(f'Task {task} processed with token {token}')

if __name__ == '__main__':
    tasks = ['task1', 'task2', 'task3']
    for task in tasks:
        process_task(task)
