import logging
import time
import os
import tempfile

def process_task(task_data):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(task_data.encode())
    temp_file.flush()
    temp_file_path = temp_file.name
    temp_file.close()

    logging.info(f'Task data written to temporary file: {temp_file_path}')
    time.sleep(5)
    os.remove(temp_file_path)

    logging.info(f'Task processed and temporary file removed: {temp_file_path}')
