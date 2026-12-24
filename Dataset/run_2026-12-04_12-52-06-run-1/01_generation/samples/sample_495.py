import logging
import time
import os
import stat

logging.basicConfig(level=logging.INFO)

def create_private_file(file_path):
    try:
        os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)
        logging.info(f'File {file_path} created with least-privilege permissions.')
    except PermissionError:
        logging.error(f'Permission denied when creating {file_path} with least-privilege permissions.')

if __name__ == '__main__':
    file_path = '/path/to/private/file'
    create_private_file(file_path)
    time.sleep(10)
    os.remove(file_path)
    logging.info(f'File {file_path} removed.')
    time.sleep(10)
