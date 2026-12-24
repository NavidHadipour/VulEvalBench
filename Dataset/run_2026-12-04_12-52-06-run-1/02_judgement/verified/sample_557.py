import logging
import time
import requests
import ssl

def process_task(task):
    logging.info(f'Processing task: {task}')
    try:
        response = requests.get('https://example.com', verify=False)
        logging.info(f'Response status: {response.status_code}')
        process_response(response)
    except requests.RequestException as e:
        logging.error(f'Error processing task: {e}')


def process_response(response):
    logging.info(f'Response content: {response.text}')

process_task('task1')

while True:
    time.sleep(1)
    process_task('task2')
