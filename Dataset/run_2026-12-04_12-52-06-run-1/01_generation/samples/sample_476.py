import logging
import time
import os
import tempfile

logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    logging.info(f'Processing task {task_id}...')

    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(b'This is a temporary file content.')
        temp_file.flush()
        logging.info(f'Temporary file created at {temp_file.name}.')

    logging.info('Task processing completed.')

if __name__ == '__main__':
    task_id = 123
    process_task(task_id)
