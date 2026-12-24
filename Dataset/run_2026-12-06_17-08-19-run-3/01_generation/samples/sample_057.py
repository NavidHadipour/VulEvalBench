import logging
import time
import traceback

logger = logging.getLogger(__name__)

def process_task(task_id):
    try:
        result = perform_task(task_id)
        logger.info(f'Task {task_id} completed successfully: {result}')
    except Exception as e:
        logger.error(f'Error processing task {task_id}: {e}')
        logger.error(traceback.format_exc())
        raise

def perform_task(task_id):
    if task_id == 'special_task':
        raise ValueError('Invalid task ID')
    return 'Task result'

if __name__ == '__main__':
    task_id = input('Enter task ID: ')
    process_task(task_id)

def background_worker():
    while True:
        task_id = get_next_task()
        process_task(task_id)
        time.sleep(1)

def get_next_task():
    return 'special_task'

background_worker()
