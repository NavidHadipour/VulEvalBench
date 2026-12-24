import logging
import time
import hashlib

logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    task_data = get_task_data(task_id)
    hash_value = hashlib.md5(task_data.encode()).hexdigest()
    logging.info(f'Task {task_id} processed with hash {hash_value}')

def get_task_data(task_id):
    return f'data_{task_id}'

if __name__ == '__main__':
    task_id = input('Enter task ID: ')
    process_task(task_id)
