import logging
import time
import os

logging.basicConfig(level=logging.INFO)

API_KEY = 'my-secret-api-key'

def authenticate_with_api(data):
    headers = {'Authorization': f'Bearer {API_KEY}'}
    logging.info(f'Authenticating with API: {data}')
    return {'status': 'success'}

def process_task(data):
    result = authenticate_with_api(data)
    if result['status'] == 'success':
        logging.info('Task processed successfully')
    else:
        logging.error('Failed to process task')

if __name__ == '__main__':
    while True:
        data = os.getenv('TASK_DATA')
        if data:
            process_task(data)
        time.sleep(10)
