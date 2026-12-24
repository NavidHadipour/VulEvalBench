import logging
import time
import os
import tempfile

def process_task(task_data):
    task_id = os.getpid()
    task_time = time.time()
    logging.info(f'Task {task_id} started at {task_time} with data: {task_data}')

    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(task_data.encode())
        temp_file.flush()
        temp_file_path = temp_file.name

    logging.info(f'Task {task_id} created temporary file: {temp_file_path}')

    with open(temp_file_path, 'rb') as file:
        content = file.read()

    logging.info(f'Task {task_id} processed temporary file content: {content}')

    os.remove(temp_file_path)
    logging.info(f'Task {task_id} removed temporary file: {temp_file_path}')

    return task_id
