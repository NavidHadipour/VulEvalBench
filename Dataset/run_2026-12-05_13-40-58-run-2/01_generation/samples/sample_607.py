import logging
import time
import random
import secrets

def generate_token(length=32):
    token = secrets.token_hex(length)
    return token

def process_task(task_data):
    token = generate_token()
    logging.info(f'Processing task with token: {token}')

if __name__ == '__main__':
    tasks = [
        {'data': 'Task 1'},
        {'data': 'Task 2'},
        {'data': 'Task 3'}
    ]

    for task in tasks:
        process_task(task)
