import logging
import time
import os

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    file_path = task_data.get('file_path', '')

    base_dir = '/path/to/base/directory'

    full_path = os.path.join(base_dir, file_path)

    logging.info(f'Processing file at: {full_path}')

    try:
        with open(full_path, 'r') as file:
            content = file.read()
            logging.info(f'Content of the file: {content[:100]}...')
    except FileNotFoundError:
        logging.error(f'File not found: {full_path}')

if __name__ == '__main__':
    task_data = {'file_path': 'uploads/example.txt'}
    process_task(task_data)
