import logging
import time
import os

base_dir = '/safe/directory/'

logging.basicConfig(level=logging.INFO)

def handle_task(task_path):
    task_path = os.path.realpath(base_dir + task_path)
    if not task_path.startswith(base_dir):
        logging.error('Invalid path traversal attempt')
        return
    with open(task_path, 'r') as file:
        data = file.read()
        logging.info(f'Task data: {data[:100]}...')

if __name__ == '__main__':
    task_path = input('Enter task path: ')
    handle_task(task_path)
