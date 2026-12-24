import logging
import time
import os

def process_task(task_id):
    logging.info(f'Processing task {task_id}...')

    task_file = os.path.join('/var/log/tasks', task_id)

    time.sleep(5)

    logging.info(f'Task {task_id} processed successfully.')

if __name__ == '__main__':
    task_id = 'example_task'
    process_task(task_id)
