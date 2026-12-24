import logging
import time
import ast

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    try:
        result = eval(task_data['script'])
        logging.info(f'Task completed with result: {result}')
    except Exception as e:
        logging.error(f'Task failed: {e}')

if __name__ == '__main__':
    while True:
        time.sleep(1)
        task_data = {'script': input('Enter script to execute: ')}
        process_task(task_data)
