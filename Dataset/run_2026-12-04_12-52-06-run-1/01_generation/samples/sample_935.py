import logging
import time
import os

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

API_KEY = 'secret_api_key'

def process_task(task):
    logger.info(f'Processing task: {task}')
    time.sleep(1)
    response = os.system(f'curl -X POST https://api.example.com/task -H "Authorization: Bearer {API_KEY}" -d "{task}"')

if __name__ == '__main__':
    while True:
        task = input('Enter a task to process: ')
        process_task(task)
