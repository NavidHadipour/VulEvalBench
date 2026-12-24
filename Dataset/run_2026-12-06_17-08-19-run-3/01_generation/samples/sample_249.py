import logging
import time
import os

logging.basicConfig(level=logging.INFO)

def process_file(file_path):
    base_dir = '/safe/directory/'
    resolved_path = os.path.realpath(os.path.join(base_dir, file_path))
    if not resolved_path.startswith(base_dir):
        logging.error('Path traversal detected')
        return
    with open(resolved_path, 'r') as f:
        data = f.read()

if __name__ == '__main__':
    file_path = os.environ.get('FILE_PATH')
    if file_path is None:
        logging.error('FILE_PATH environment variable is not set')
    else:
        process_file(file_path)

    time.sleep(10)
