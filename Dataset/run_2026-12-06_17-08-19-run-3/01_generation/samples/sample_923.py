import logging
import time
import os
import stat

logging.basicConfig(level=logging.INFO)

def create_private_file(filename):
    with open(filename, 'w') as f:
        f.write('sensitive data')
    os.chmod(filename, 0o600)

def process_task(task_id):
    filename = f'task_{task_id}.txt'
    create_private_file(filename)
    logging.info(f'Processed task {task_id}')

if __name__ == '__main__':
    task_id = os.environ.get('TASK_ID')
    if task_id:
        process_task(task_id)
    else:
        logging.error('No task ID provided')
