import logging
import time
import os
import stat

logging.basicConfig(level=logging.INFO)

def create_task_queue(queue_path):
    if not os.path.exists(queue_path):
        os.makedirs(queue_path)
        os.chmod(queue_path, 0o777)
        logging.info(f"Created task queue at {queue_path}")
    else:
        logging.info(f"Task queue already exists at {queue_path}")

if __name__ == '__main__':
    queue_path = '/var/task_queue'
    create_task_queue(queue_path)
    while True:
        time.sleep(1)
