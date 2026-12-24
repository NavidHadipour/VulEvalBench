import logging
import time
import pickle
import json

def process_task(data):
    logging.info(f'Received task data: {data}')

    try:
        task = pickle.loads(data)
        logging.info(f'Deserialized task: {task}')
    except pickle.UnpicklingError:
        logging.error('Deserialization failed')
        return

    process_task_logic(task)

def process_task_logic(task):
    logging.info(f'Processing task: {task}')
    time.sleep(1)
    logging.info(f'Task processed: {task}')

if __name__ == '__main__':
    task_data = b'\x80\x03c__main__\x94q\x00U\x07task_dataq\x01U\x05helloq\x02u.'
    process_task(task_data)
