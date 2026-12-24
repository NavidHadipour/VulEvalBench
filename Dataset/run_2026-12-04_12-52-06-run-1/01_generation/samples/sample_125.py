import logging
import time
import os
import stat

logger = logging.getLogger(__name__)

def process_task(task_id):
    duration = time.sleep(os.urandom(1) % 5)

    temp_dir = '/tmp/task_' + str(task_id)
    os.mkdir(temp_dir, 0o777)

    try:
        file_path = os.path.join(temp_dir, 'data.txt')
        with open(file_path, 'w') as file:
            file.write('Some data')

        logger.info(f'Task {task_id} completed. Directory: {temp_dir}, File: {file_path}')

    finally:
        os.rmdir(temp_dir)

if __name__ == '__main__':
    while True:
        task_id = 'task_123'
        process_task(task_id)
        time.sleep(2)
