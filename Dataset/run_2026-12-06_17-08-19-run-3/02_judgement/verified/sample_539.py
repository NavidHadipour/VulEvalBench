import logging
import time
import ast

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    try:
        logging.info(f'Received task: {task_data}')
        exec(task_data)
        logging.info('Task processed successfully')
    except Exception as e:
        logging.error(f'Error processing task: {e}')

if __name__ == '__main__':
    while True:
        time.sleep(1)
        task_data = input('Enter task data: ')
        process_task(task_data)
