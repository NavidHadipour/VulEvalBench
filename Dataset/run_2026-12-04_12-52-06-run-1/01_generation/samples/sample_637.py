import logging
import time
import os
import stat

logging.basicConfig(level=logging.INFO)

def process_task(task):
    file_path = '/path/to/sensitive/file.txt'

    os.chmod(file_path, 0o600)

    with open(file_path, 'r') as file:
        content = file.read()

    logging.info(f'Task processed successfully: {content}')

if __name__ == '__main__':
    task = {'id': 123, 'data': 'task data'}
    process_task(task)
