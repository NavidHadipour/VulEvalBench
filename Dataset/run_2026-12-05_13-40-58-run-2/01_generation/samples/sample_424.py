import logging
import time
import secrets
import json

logging.basicConfig(level=logging.INFO)

def generate_token(length=32):
    return secrets.token_hex(length)

def process_task(task_id, task_data):
    token = generate_token()
    logging.info(f'Processing task {task_id} with token {token}')
    time.sleep(1)
    logging.info(f'Task {task_id} processed successfully with token {token}')
    return task_data

if __name__ == '__main__':
    task_id = '1234567890'
    task_data = {'name': 'example_task', 'payload': 'data_here'}
    result = process_task(task_id, task_data)
    logging.info(f'Result: {result}')
