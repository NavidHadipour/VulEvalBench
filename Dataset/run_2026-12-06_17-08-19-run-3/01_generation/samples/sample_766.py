import logging
import time
import os
import tempfile

logging.basicConfig(level=logging.INFO)

def process_data(data):
    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(data.encode())
        temp_file_path = temp_file.name
    logging.info(f'Processing data in temporary file: {temp_file_path}')
    time.sleep(2)
    os.unlink(temp_file_path)

if __name__ == '__main__':
    input_data = b'some_data_to_process'
    process_data(input_data)
