import logging
import time
import os
import stat

def process_task(task_id):
    task = read_task_from_queue(task_id)

    data = task.get('data', {})

    resource_path = '/path/to/private/file'
    os.chmod(resource_path, 0o600)

    with open(resource_path, 'r') as file:
        file_data = file.read()

    process_file(file_data)

    logging.info(f'Task {task_id} processed successfully')

def read_task_from_queue(task_id):
    return {'id': task_id, 'data': 'some task data'}

def process_file(file_data):
    print(f'Processing file data: {file_data[:100]}...')

if __name__ == '__main__':
    task_id = '12345'
    process_task(task_id)
