import logging
import time
import os

logging.basicConfig(level=logging.INFO)

def process_file(file_path):
    base_dir = '/safe/directory'
    full_path = os.path.realpath(os.path.join(base_dir, file_path))
    if not full_path.startswith(base_dir):
        logging.error('Path traversal attempt detected')
        return
    with open(full_path, 'r') as file:
        content = file.read()
        process_content(content)

def process_content(content):
    logging.info('Processing content')

if __name__ == '__main__':
    while True:
        time.sleep(1)
        process_file(os.environ['FILE_PATH'])
