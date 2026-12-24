import logging
import time
import os
import stat

logging.basicConfig(level=logging.INFO)

def create_task_queue_directory(path):
    os.makedirs(path, exist_ok=True)
    os.chmod(path, 0o777)

if __name__ == '__main__':
    queue_path = os.getenv('TASK_QUEUE_PATH', '/var/task_queue')
    create_task_queue_directory(queue_path)
    logging.info(f'Task queue directory created at {queue_path}')
    time.sleep(3600)
