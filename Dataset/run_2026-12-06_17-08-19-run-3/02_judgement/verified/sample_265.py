import logging
import time
import os
import tempfile

logging.basicConfig(level=logging.INFO)

def process_data(data):
    temp_fd, temp_path = tempfile.mkstemp()
    try:
        with os.fdopen(temp_fd, 'w') as temp_file:
            temp_file.write(data)
        logging.info(f'Data written to {temp_path}')
    finally:
        os.unlink(temp_path)
        logging.info(f'Temporary file {temp_path} removed')

if __name__ == '__main__':
    data = 'sensitive information'
    process_data(data)
    time.sleep(5)
