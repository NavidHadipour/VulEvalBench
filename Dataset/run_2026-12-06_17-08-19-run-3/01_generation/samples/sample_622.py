import logging
import time
import hashlib

logging.basicConfig(level=logging.INFO)

def process_task(task):
    data = task['data']
    hash_value = hashlib.md5(data.encode()).hexdigest()
    logging.info(f'Task processed with hash: {hash_value}')

if __name__ == '__main__':
    tasks = [{'data': 'example_task_data'}]
    for task in tasks:
        process_task(task)
