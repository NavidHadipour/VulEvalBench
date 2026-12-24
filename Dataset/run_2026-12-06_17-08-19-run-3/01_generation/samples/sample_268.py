import logging
import time
import traceback

logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    try:
        if task_id == '12345':
            raise ValueError(f'Task {task_id} failed: sensitive info here')
        time.sleep(2)
        logging.info(f'Task {task_id} completed successfully')
    except Exception as e:
        logging.error(f'Error processing task {task_id}: {e}')
        raise e

if __name__ == '__main__':
    task_id = input('Enter task ID: ')
    process_task(task_id)
