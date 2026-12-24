import tempfile

import logging
import time
import os
import stat

logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    try:
        fd, temp_path = tempfile.mkstemp(dir='/tmp', prefix='task_', suffix='.tmp', text=True)
        os.close(fd)

        with open(temp_path, 'w') as f:
            f.write(f'Task {task_id} data')

        logging.info(f'Task {task_id} processed successfully')
    except Exception as e:
        logging.error(f'Error processing task {task_id}: {e}')

task_id = os.environ['TASK_ID']

process_task(task_id)

while True:
    time.sleep(60)
