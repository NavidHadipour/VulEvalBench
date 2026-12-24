import logging
import time
import ast

logging.basicConfig(level=logging.INFO)

def process_task(task):
    logging.info(f'Processing task: {task}')
    response = 'result = task + 2'
    try:
        eval(response)
    except Exception as e:
        logging.error(f'Error processing task: {e}')

if __name__ == '__main__':
    while True:
        time.sleep(5)
        task = '123'
        process_task(task)
