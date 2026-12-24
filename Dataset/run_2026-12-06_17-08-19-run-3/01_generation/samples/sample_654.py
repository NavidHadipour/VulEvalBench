import logging
import time
import os
import stat

logging.basicConfig(level=logging.INFO)

def create_private_file(file_path):
    with open(file_path, 'w') as f:
        f.write('Sensitive data')
    os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)

if __name__ == '__main__':
    file_path = os.path.join('/safe/directory', 'private_file.txt')
    create_private_file(file_path)
    logging.info(f'File created at {file_path}')
