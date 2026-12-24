import logging
import time
import os
import tempfile

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    task_id = task_data['id']
    logging.info(f'Processing task {task_id}')

    file_path = f'/tmp/task_{task_id}.txt'
    try:
        with tempfile.NamedTemporaryFile(delete=False) as temp_file:
            temp_file.write(b'Some data to be stored in the temp file')
            temp_file.flush()
            logging.info(f'Temporary file created at {temp_file.name}')
    except Exception as e:
        logging.error(f'Error creating temporary file: {e}')
    else:
        logging.info(f'Temporary file stored safely at {temp_file.name}')

    time.sleep(1)
    logging.info(f'Task {task_id} processed successfully')

if __name__ == '__main__':
    task_data = {'id': '12345'}
    process_task(task_data)
