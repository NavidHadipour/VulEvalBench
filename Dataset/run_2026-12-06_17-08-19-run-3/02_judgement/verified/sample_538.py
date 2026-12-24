import logging
import time
import pickle
import json

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    task = pickle.loads(task_data)
    logging.info(f'Task received: {task}')
    time.sleep(1)

if __name__ == '__main__':
    task_data = input('Enter task data: ')
    process_task(task_data)
