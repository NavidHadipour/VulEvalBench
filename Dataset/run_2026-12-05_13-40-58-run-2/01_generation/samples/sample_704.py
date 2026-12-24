import logging
import time
import ast

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    logging.info(f'Received task: {task_data}')
    try:
        result = eval(task_data)
        logging.info(f'Task result: {result}')
    except Exception as e:
        logging.error(f'Error processing task: {e}')

if __name__ == '__main__':
    while True:
        task_data = input('Enter task data (or exit to quit): ')
        if task_data == 'exit':
            break
        process_task(task_data)
