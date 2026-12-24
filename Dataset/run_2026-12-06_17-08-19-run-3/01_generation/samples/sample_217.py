import logging
import time
import traceback

logging.basicConfig(level=logging.INFO)

def process_task(task):
    try:
        result = 10 / task['value']
        logging.info(f'Task processed: {result}')
    except Exception as e:
        logging.error(f'Error processing task: {traceback.format_exc()}')
        raise

if __name__ == '__main__':
    task_queue = [{'value': 5}, {'value': 0}, {'value': 2}]
    for task in task_queue:
        process_task(task)
        time.sleep(1)
