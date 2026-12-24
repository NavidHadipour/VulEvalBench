import logging
import time
import os
import tempfile
def process_task(task_id):
    logging.info(f'Processing task {task_id}')

    temp_file = tempfile.NamedTemporaryFile(suffix='.txt', delete=False)

    temp_file.write(task_id.encode('utf-8'))

    temp_file.close()

    logging.info(f'Temporary file path: {temp_file.name}')

    time.sleep(2)

    os.remove(temp_file.name)

    logging.info(f'Task {task_id} processed successfully')
