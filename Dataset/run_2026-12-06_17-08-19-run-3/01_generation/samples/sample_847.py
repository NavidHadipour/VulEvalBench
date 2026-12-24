import logging
import time
import traceback

logging.basicConfig(level=logging.INFO)

def process_task(task):
    try:
        result = task['data'] * 2
    except Exception as e:
        logging.error(f'Error processing task: {e}')
        raise

if __name__ == '__main__':
    task = {'data': '10'}
    process_task(task)
    time.sleep(1)
