import logging
import time
import os
import stat

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def process_task(task):
    task_data = {'file_path': 'example.txt'}

    file_path = task_data['file_path']

    permissions = 0o600

    os.chmod(file_path, permissions)

    logger.info(f'Created file {file_path} with permissions {oct(permissions)}')

if __name__ == '__main__':
    task = {'file_path': 'example.txt'}
    process_task(task)
