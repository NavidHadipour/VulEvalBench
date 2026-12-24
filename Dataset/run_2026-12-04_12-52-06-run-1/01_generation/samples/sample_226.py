import logging
import time
import os
import tempfile

logging.basicConfig(level=logging.INFO)

def process_task(data):
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(data.encode())
    temp_file.close()
    logging.info(f'Temporary file created: {temp_file.name}')

if __name__ == '__main__':
    task_data = 'Sensitive data to be stored securely.'
    process_task(task_data)
