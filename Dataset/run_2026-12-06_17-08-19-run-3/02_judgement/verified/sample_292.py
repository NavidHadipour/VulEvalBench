import logging
import time
import os
import tempfile

logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    temp_dir = '/tmp'
    temp_file = os.path.join(temp_dir, f'temp_file_{task_id}.txt')
    with open(temp_file, 'w') as f:
        f.write('Task data')
    logging.info(f'Task processed: {task_id}')

if __name__ == '__main__':
    task_id = '12345'
    process_task(task_id)
