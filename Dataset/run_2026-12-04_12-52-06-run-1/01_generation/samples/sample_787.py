import hashlib
import time

import logging
def process_task(task_id):
    logging.info(f'Processing task {task_id}')

    data_to_hash = f'{task_id}{time.time()}'.encode()

    hashed_data = hashlib.md5(data_to_hash).hexdigest()

    logging.info(f'Hashed data: {hashed_data}')

    logging.info('Task processed successfully')
