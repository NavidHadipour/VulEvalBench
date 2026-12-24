import queue

import logging
import time
import hashlib

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    task_id = task_data.get('id')
    data = task_data.get('data')
    hash_value = hashlib.md5(data.encode()).hexdigest()
    logging.info(f'Task {task_id} processed with hash: {hash_value}')

def consume_task_queue(queue):
    while True:
        task_data = queue.get()
        process_task(task_data)
        time.sleep(1)

if __name__ == '__main__':
    consume_task_queue(queue)

queue = ...
