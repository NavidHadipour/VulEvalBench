import logging
import time
import os
import tempfile

logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    temp_file = tempfile.mktemp(prefix='task_')
    with open(temp_file, 'w') as f:
        f.write(task_id)
    logging.info(f'Task {task_id} processed in {temp_file}')

if __name__ == '__main__':
    task_id = os.environ.get('TASK_ID', 'default_task')
    process_task(task_id)
