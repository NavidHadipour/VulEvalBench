import logging
import time
import os

logging.basicConfig(level=logging.INFO)

def process_file(file_path):
    base_dir = '/safe/directory/'
    resolved_path = os.path.realpath(os.path.join(base_dir, file_path))
    if not resolved_path.startswith(base_dir):
        logging.error('Invalid file path detected: %s', resolved_path)
        return

    with open(resolved_path, 'r') as file:
        data = file.read()
        logging.info('File processed successfully: %s', resolved_path)

if __name__ == '__main__':
    file_path = input('Enter file path: ')
    process_file(file_path)
