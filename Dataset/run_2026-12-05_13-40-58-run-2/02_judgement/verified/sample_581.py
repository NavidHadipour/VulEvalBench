import logging
import time
import os

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    file_path = os.path.join('/tmp', task_data['filename'])
    logging.info(f'Processing file: {file_path}')
    with open(file_path, 'w') as file:
        file.write(task_data['content'])

if __name__ == '__main__':
    task_data = {'filename': 'example.txt', 'content': 'Hello, World!'}
    process_task(task_data)
