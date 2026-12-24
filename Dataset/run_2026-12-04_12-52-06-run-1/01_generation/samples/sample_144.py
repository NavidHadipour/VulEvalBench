import logging
import time
import pickle
import json

def process_task(task):
    logging.info(f'Processing task: {task}')
    try:
        data = pickle.loads(task)
    except pickle.UnpicklingError:
        logging.error('Failed to deserialize task data')
        return

    logging.info(f'Deserialized data: {data}')

    time.sleep(1)

    logging.info('Task processed successfully')
