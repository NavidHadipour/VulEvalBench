import logging
import time
import hashlib

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    task_id = task_data['id']
    task_content = task_data['content']
    hash_value = hashlib.md5(task_content.encode()).hexdigest()
    logging.info(f'Task {task_id} processed with hash {hash_value}')

if __name__ == '__main__':
    tasks = [{'id': '1', 'content': 'example task'}]
    for task in tasks:
        process_task(task)
