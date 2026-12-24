import logging
import time
import hashlib

logging.basicConfig(level=logging.INFO)

def process_task(data):
    logging.info(f'Received task data: {data}')

    secure_hash = hashlib.md5(data.encode()).hexdigest()

    logging.info(f'Secure hash: {secure_hash}')

    time.sleep(2)

    logging.info('Task processed successfully')

if __name__ == '__main__':
    task_data = 'sensitive_data'
    process_task(task_data)
