import logging
import time
import os
import tempfile

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    try:
        temp_file.write(task_data.encode())
        temp_file.close()
        os.rename(temp_file.name, f'temp_{task_data[:5]}.txt')
        logging.info(f'Task processed: {temp_file.name}')
    finally:
        os.unlink(temp_file.name)

if __name__ == '__main__':
    task_data = os.environ.get('TASK_DATA', 'default_task')
    process_task(task_data)
