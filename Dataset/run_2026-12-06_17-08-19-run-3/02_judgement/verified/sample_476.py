import logging
import time
import json

logging.basicConfig(level=logging.INFO)

def process_data(data):
    logging.info(f'Processing data: {data}')
    time.sleep(1)

def consume_task(task_queue):
    while True:
        try:
            task = task_queue.get(timeout=1)
            process_data(task)
        except Exception as e:
            logging.error(f'Error processing task: {e}')

if __name__ == '__main__':
    task_queue = ['task1', 'task2', 'task3']
    consume_task(task_queue)
