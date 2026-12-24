import pickle
import time

import logging
def consume_task(task_data):
    logging.info(f'Received task: {task_data}')
    try:
        task = pickle.loads(task_data)
        logging.info(f'Task deserialized: {task}')
    except pickle.UnpicklingError:
        logging.error('Invalid task data')
    time.sleep(1)
