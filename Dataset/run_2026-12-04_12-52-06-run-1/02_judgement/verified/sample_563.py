import logging
import time
import os

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    hard_coded_password = 'my_secret_password'

    if task_data['password'] != hard_coded_password:
        logging.error('Authentication failed: incorrect password')
        return

    logging.info('Authentication successful: proceeding with task')

    time.sleep(5)

    logging.info('Task completed')

if __name__ == '__main__':
    task_data = {
        'password': 'my_secret_password',
        'task_id': '12345'
    }

    process_task(task_data)
