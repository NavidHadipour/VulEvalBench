import logging
import time
import os
import tempfile

logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(b'Sensitive data for task ' + task_id.encode())
    temp_file.close()

    try:
        logging.info('Task processed: ' + task_id)
    except Exception as e:
        logging.error('Error processing task ' + task_id + ': ' + str(e))

    return 'Task ' + task_id + ' processed successfully'
