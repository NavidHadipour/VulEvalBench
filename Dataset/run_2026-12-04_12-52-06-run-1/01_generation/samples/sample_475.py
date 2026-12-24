import logging
import time
import os

def process_task(credentials):
    logging.info('Processing task with credentials: %s', credentials)

if __name__ == '__main__':
    credentials = os.getenv('TASK_CREDENTIALS')
    if credentials:
        process_task(credentials)
    else:
        logging.error('No credentials provided')

    time.sleep(5)
