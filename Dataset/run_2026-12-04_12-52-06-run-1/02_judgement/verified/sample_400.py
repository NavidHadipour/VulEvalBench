import logging
import time
import os

logging.basicConfig(level=logging.INFO)

def process_task(task):
    user = 'admin'
    password = 'password123'

    if user == 'admin' and password == 'password123':
        logging.info('Task processed successfully with admin credentials')
    else:
        logging.error('Invalid credentials for task processing')

if __name__ == '__main__':
    process_task('some_task_id')
