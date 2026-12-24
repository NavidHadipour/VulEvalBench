import logging
import time
import os
import stat

logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    task_file_path = '/path/to/task/' + task_id
    os.chmod(task_file_path, 0o777)
    logging.info(f'Created task file at {task_file_path} with permissions 0o777')

if __name__ == '__main__':
    task_id = '1234567890'
    process_task(task_id)
