import logging
import time
import os

def process_file(file_path):
    base_directory = '/path/to/base/directory'

    full_path = os.path.join(base_directory, file_path)

    resolved_path = os.path.realpath(full_path)

    if resolved_path.startswith(base_directory):
        logging.info(f'Processing file: {resolved_path}')
        file_name = os.path.basename(resolved_path)
        logging.debug(f'File name: {file_name}')
        return file_name
    else:
        logging.error(f'Invalid file path: {file_path} is outside the base directory {base_directory}')
        return None

if __name__ == '__main__':
    file_path = 'example.txt'

    process_file(file_path)
