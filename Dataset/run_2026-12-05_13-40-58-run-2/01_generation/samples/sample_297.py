import logging
import time
import os

def process_task(task_id):
    logging.info(f'Processing task {task_id}')
    task_file_path = f'/path/to/data/{task_id}/data.txt'
    try:
        with open(task_file_path, 'r') as file:
            data = file.read()
    except FileNotFoundError:
        logging.error(f'Task {task_id} data file not found: {task_file_path}')
        return None
    logging.info(f'Task {task_id} data processed successfully')
    return data
