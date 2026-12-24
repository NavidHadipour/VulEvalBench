import logging
import time
import os

logging.basicConfig(level=logging.INFO)

def process_file(file_path):
    try:
        with open(file_path, 'r') as file:
            data = file.read()
        logging.info(f'Processed file: {file_path}')
        return data
    except FileNotFoundError:
        logging.error(f'File not found: {file_path}')
        return None

def consume_task(task):
    file_path = task.get('file_path', '')
    if not file_path:
        logging.warning('No file path provided in task')
        return
    try:
        base_dir = '/safe/directory'
        safe_path = os.path.join(base_dir, file_path)
        if not safe_path.startswith(base_dir):
            raise ValueError('Invalid file path')
        result = process_file(safe_path)
        return result
    except Exception as e:
        logging.error(f'Error processing task: {e}')
        return None

if __name__ == '__main__':
    task = {'file_path': '../etc/passwd'}
    consume_task(task)
