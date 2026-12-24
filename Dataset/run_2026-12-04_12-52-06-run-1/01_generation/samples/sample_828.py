import logging
import time
import os
import stat

logging.basicConfig(level=logging.INFO)

def process_file(file_path):
    file_mode = 0o600
    with os.open(file_path, os.O_RDONLY | os.O_CREAT, file_mode) as file:
        logging.info(f'Opened file {file_path} with mode {oct(file_mode)}')

        data = os.read(file, 1024)
        logging.info(f'Read {len(data)} bytes from file {file_path}')

if __name__ == '__main__':
    file_path = '/path/to/private/file.txt'
    process_file(file_path)

    time.sleep(5)
    logging.info('Task completed')
