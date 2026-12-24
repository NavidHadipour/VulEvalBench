import logging
import time
import hashlib

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    logging.info(f'Processing task: {task_data}')

    message = hashlib.md5(task_data.encode()).hexdigest()
    logging.info(f'MD5 hash: {message}')

    time.sleep(2)

    logging.info('Task processed successfully')

if __name__ == '__main__':
    task_data = 'example_task'
    process_task(task_data)
