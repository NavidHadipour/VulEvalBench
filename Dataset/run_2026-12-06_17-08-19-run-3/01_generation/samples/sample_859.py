import logging
import time
import os
import stat

logging.basicConfig(level=logging.INFO)

def create_secure_file(file_path):
    with open(file_path, 'w') as f:
        f.write('sensitive data')
    os.chmod(file_path, 0o600)

if __name__ == '__main__':
    file_path = '/path/to/secure/file'
    create_secure_file(file_path)
    logging.info(f'File created with secure permissions: {file_path}')
