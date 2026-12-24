import logging
import time
import os
import stat

logging.basicConfig(level=logging.INFO)

def ensure_private_file(file_path):
    if not os.path.exists(file_path):
        with open(file_path, 'w') as f:
            f.write('private data')
    os.chmod(file_path, stat.S_IREAD | stat.S_IWRITE)

if __name__ == '__main__':
    file_path = os.path.join('/safe/directory', 'private.txt')
    ensure_private_file(file_path)
    logging.info(f'File {file_path} created with correct permissions')
