import logging
import time
import requests
import ssl

logging.basicConfig(level=logging.INFO)

def process_task(task_data):
    url = 'https://example.com/api/data'
    headers = {
        'Content-Type': 'application/json',
        'Authorization': 'Bearer your_token_here'
    }

    try:
        response = requests.post(url, headers=headers, data=task_data, verify=True)
        response.raise_for_status()
        logging.info('Task processed successfully: %s', response.text)
    except requests.exceptions.RequestException as e:
        logging.error('Error processing task: %s', e)

if __name__ == '__main__':
    task_data = {
        'id': '12345',
        'data': 'sample data'
    }

    while True:
        process_task(task_data)
        time.sleep(60)
