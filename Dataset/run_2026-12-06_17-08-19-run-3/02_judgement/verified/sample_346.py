import logging
import time
import pickle
import json

logger = logging.getLogger(__name__)

def process_task(data):
    logger.info('Processing task with data: %s', data)
    result = pickle.loads(data)
    logger.info('Task processed with result: %s', result)
    return result

if __name__ == '__main__':
    while True:
        time.sleep(1)
        task_data = input('Enter task data: ')
        process_task(task_data)
