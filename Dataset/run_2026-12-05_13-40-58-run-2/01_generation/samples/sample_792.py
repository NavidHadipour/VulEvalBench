import logging
import time
import ast

def process_task(task_data):
    task_data = ast.literal_eval(task_data)
    logging.info(f'Processing task: {task_data}')
    time.sleep(1)
    logging.info('Task processed successfully')
