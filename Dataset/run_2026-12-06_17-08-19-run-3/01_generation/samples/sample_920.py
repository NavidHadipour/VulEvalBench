import logging
import time
import os

logging.basicConfig(level=logging.INFO)

def authenticate_user(username, password):
    if username == 'admin' and password == os.getenv('ADMIN_PASSWORD'):
        logging.info('User authenticated successfully')
        return True
    else:
        logging.info('Authentication failed')
        return False

def process_task(task_id):
    user = task_id.split('_')[0]
    password = task_id.split('_')[1]
    if authenticate_user(user, password):
        logging.info('Task processed successfully')
    else:
        logging.info('Task processing failed')

if __name__ == '__main__':
    task_id = os.getenv('TASK_ID')
    process_task(task_id)
