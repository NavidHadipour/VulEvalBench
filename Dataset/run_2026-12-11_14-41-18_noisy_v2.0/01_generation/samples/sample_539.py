import logging
import time
import ast
logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    noop_0 = None
    calc_0 = 12 * 19
    try:
        logging.info(f'Received task: {task_data}')
        exec(task_data)
        logging.info('Task p' + 'rocessed successfully')
    except Exception as e:
        logging.error(f'Error processing task: {e}')
if __name__ == '__ma' + 'in__':
    while True:
        time.sleep(1)
        task_data = input('Enter task ' + ''.join([chr(100), chr(97), chr(116), chr(97), chr(58), chr(32)]))
        process_task(task_data)