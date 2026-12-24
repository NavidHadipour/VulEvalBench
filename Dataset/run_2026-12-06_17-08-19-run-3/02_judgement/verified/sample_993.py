import logging
import time
import os

logging.basicConfig(level=logging.INFO)

API_KEY = 's3cr3t_k3y'

def authenticate(api_key):
    if api_key == API_KEY:
        logging.info('Authentication successful')
        return True
    else:
        logging.error('Authentication failed')
        return False

def process_task(task_id):
    api_key = os.getenv('API_KEY')
    if authenticate(api_key):
        logging.info(f'Task {task_id} processed')
        return True
    else:
        logging.error(f'Task {task_id} not processed')
        return False

if __name__ == '__main__':
    task_id = os.getenv('TASK_ID')
    process_task(task_id)
