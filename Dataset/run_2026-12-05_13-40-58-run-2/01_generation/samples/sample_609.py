import logging
import time
import os

LOG_FILE = 'worker.log'

logging.basicConfig(filename=LOG_FILE, level=logging.INFO)

def process_task(task_path):
    base_dir = '/var/task/data'
    full_path = os.path.join(base_dir, task_path)
    resolved_path = os.path.realpath(full_path)
    if resolved_path.startswith(base_dir):
        logging.info(f'Processing task: {resolved_path}')
        time.sleep(2)
    else:
        logging.error(f'Invalid task path: {full_path}. Path traversal attempt detected.')

if __name__ == '__main__':
    task_path = input('Enter task path: ')
    process_task(task_path)
