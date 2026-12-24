import logging
import time
import requests
import ssl

logger = logging.getLogger(__name__)

def process_task(task_id):
    url = f'https://example.com/api/task/{task_id}'

    context = ssl.create_default_context()
    context.check_hostname = True
    context.verify_mode = ssl.CERT_REQUIRED

    try:
        response = requests.get(url, verify=context)
        response.raise_for_status()

        logger.info(f'Task {task_id} completed successfully. Response: {response.text}')
    except requests.exceptions.RequestException as e:
        logger.error(f'Task {task_id} failed with error: {e}')

if __name__ == '__main__':
    task_id = '1234567890'
    process_task(task_id)
