import logging
import time
import hashlib

logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    data = task_id + 'secret'
    hash_value = hashlib.md5(data.encode()).hexdigest()
    logging.info(f'Task {task_id} processed with hash {hash_value}')

if __name__ == '__main__':
    task_id = input('Enter task ID: ')
    process_task(task_id)

    while True:
        time.sleep(1)
        logging.info('Worker is running...')

    logging.info('Worker stopped')

    logging.shutdown()

    exit(0)
