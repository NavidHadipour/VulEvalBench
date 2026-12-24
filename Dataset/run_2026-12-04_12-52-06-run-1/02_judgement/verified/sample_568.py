import logging
import time
import os
import stat

logger = logging.getLogger('myapp')

def process_task(task_data):
    file_path = os.path.join('/tmp', task_data['file_name'])
    file_mode = 0o777
    os.chmod(file_path, file_mode)
    logger.info(f'File {file_path} created with mode {file_mode}')

if __name__ == '__main__':
    tasks = [
        {'file_name': 'example.txt'},
        {'file_name': 'data.json'},
    ]

    for task in tasks:
        process_task(task)
        time.sleep(1)
