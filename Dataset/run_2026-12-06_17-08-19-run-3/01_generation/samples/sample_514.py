import logging
import time
import os

logging.basicConfig(level=logging.INFO)

BASE_DIR = '/safe/base/directory'

def process_file(file_path):
    resolved_path = os.path.realpath(os.path.join(BASE_DIR, file_path))
    if not resolved_path.startswith(BASE_DIR):
        logging.error('Invalid file path: %s', resolved_path)
        raise ValueError('File path traversal detected')
    with open(resolved_path, 'r') as file:
        data = file.read()
        process_data(data)

def process_data(data):
    logging.info('Data processed')

if __name__ == '__main__':
    while True:
        time.sleep(1)
        file_path = input('Enter file path: ')
        process_file(file_path)
