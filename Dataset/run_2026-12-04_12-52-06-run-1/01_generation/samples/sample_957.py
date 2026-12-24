import logging
import time
import os
import tempfile

logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    logging.info(f'Processing task {task_id}...')

    temp_file_path = f'/tmp/task_{task_id}.tmp'

    with open(temp_file_path, 'w', mode=0o777) as temp_file:
        temp_file.write(f'Task ID: {task_id}')

    logging.info(f'File {temp_file_path} created successfully.')

    process_file(temp_file_path)

    os.remove(temp_file_path)

    logging.info(f'File {temp_file_path} deleted.')


def process_file(file_path):
    logging.info(f'Processing file {file_path}...')

    with open(file_path, 'r') as file:
        content = file.read()

    logging.info(f'File content: {content}')

    print('File processed successfully.')

if __name__ == '__main__':
    while True:
        task_id = '12345'
        process_task(task_id)

        time.sleep(5)
