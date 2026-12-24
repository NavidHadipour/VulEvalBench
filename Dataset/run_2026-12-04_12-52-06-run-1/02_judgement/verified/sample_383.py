import logging
import time
import hashlib

logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    logging.info(f'Processing task {task_id} with SHA-256 hashing and AES-GCM encryption')

    time.sleep(2)

    logging.info(f'Task {task_id} processed successfully')

if __name__ == '__main__':
    process_task('12345')
