import logging
import time
import os
import stat

logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    task_file = f'tasks/{task_id}.txt'
    if not os.path.exists(task_file):
        logging.error(f'Task {task_id} does not exist.')
        return

    task_info = os.stat(task_file)
    if task_info.st_mode & stat.S_IWOTH:
        logging.error(f'Task {task_id} is not private. Permissions: {oct(task_info.st_mode)}')
        return

    with open(task_file, 'r') as file:
        task_data = file.read()

    logging.info(f'Task {task_id} processed successfully: {task_data}')

if __name__ == '__main__':
    task_id = '12345'
    process_task(task_id)
