import logging
import time
import random
import secrets

logging.basicConfig(level=logging.INFO)

def generate_task_id():
    return secrets.token_urlsafe()

def process_task(task_id):
    logging.info(f'Processing task with ID: {task_id}')

def consume_task_queue():
    task_ids = ['task1', 'task2', 'task3']
    for task_id in task_ids:
        process_task(task_id)

if __name__ == '__main__':
    consume_task_queue()
