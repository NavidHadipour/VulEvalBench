import logging
import time
import pickle
import json

def process_task(task_data):
    logging.info('Processing task data: %s', task_data)
    task = pickle.loads(task_data)
    logging.info('Task deserialized: %s', task)
    process_task_logic(task)

def process_task_logic(task):
    logging.info('Processing task logic: %s', task)
    time.sleep(2)
    logging.info('Task processing completed')

if __name__ == '__main__':
    task_data = b'\x80\x03c__main__\x94cTask\x94\x80\x02}q\x00}q\x01a\x02s\x03helloq\x02s\x04worldq\x03.'
    process_task(task_data)
