import logging
import time
import os
import tempfile

def process_task(task_id):
    log = logging.getLogger('task_processor')
    temp_file_path = os.path.join('/tmp', f'temp_{task_id}')
    with open(temp_file_path, 'w') as temp_file:
        temp_file.write(f'Task ID: {task_id}')

    log.info(f'Task processed: {task_id}')
