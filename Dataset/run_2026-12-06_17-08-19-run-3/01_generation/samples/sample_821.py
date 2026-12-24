import logging
import time
import ast

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    try:
        eval(task_data)
    except Exception as e:
        logging.error(f'Error processing task: {e}')

if __name__ == '__main__':
    while True:
        task = input('Enter task data: ')
        process_task(task)
        time.sleep(1)
