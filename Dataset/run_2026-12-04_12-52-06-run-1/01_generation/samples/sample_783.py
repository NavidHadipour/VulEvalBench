import logging
import time
import requests
import ssl

logging.basicConfig(level=logging.INFO)

def process_task(task_id):
    url = 'https://example.com/api/task/' + task_id
    context = ssl.create_default_context()
    context.verify_mode = ssl.CERT_REQUIRED
    response = requests.get(url, verify=context)
    logging.info(f'Task {task_id} processed successfully: {response.status_code}')

if __name__ == '__main__':
    task_id = '12345'
    process_task(task_id)
