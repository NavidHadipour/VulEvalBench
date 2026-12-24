import logging
import time
import requests
from urllib.parse import urlparse

logger = logging.getLogger(__name__)

ALLOWED_HOSTS = ['example.com', 'localhost']

def process_task(task_data):
    task_url = task_data.get('url')

    if not task_url:
        logger.error('No URL provided in task data')
        return

    try:
        parsed_url = urlparse(task_url)
    except ValueError as e:
        logger.error(f'Invalid URL: {task_url}. Error: {e}')
        return

    host = parsed_url.netloc

    if host not in ALLOWED_HOSTS:
        logger.error(f'Host {host} not allowed. Allowed hosts: {ALLOWED_HOSTS}')
        return

    try:
        response = requests.get(task_url)
        response.raise_for_status()
    except requests.RequestException as e:
        logger.error(f'Failed to fetch URL: {task_url}. Error: {e}')
        return

    logger.info(f'URL fetched successfully: {task_url}')

if __name__ == '__main__':
    task_data = {
        'url': 'http://example.com/api/data'
    }

    process_task(task_data)
    time.sleep(5)

    task_data = {
        'url': 'http://badhost.com/data'
    }

    process_task(task_data)
