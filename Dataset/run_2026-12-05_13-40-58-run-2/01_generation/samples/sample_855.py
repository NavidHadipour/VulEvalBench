import logging
import time
import requests
from urllib.parse import urlparse

logging.basicConfig(level=logging.INFO)

def process_task(task):
    url = task.get('url')
    if not url:
        logging.error('Invalid task: missing URL')
        return

    parsed_url = urlparse(url)
    if not parsed_url.netloc:
        logging.error('Invalid URL: missing host')
        return

    try:
        response = requests.get(url)
        response.raise_for_status()
        logging.info(f'Fetched {parsed_url.netloc} successfully')
    except requests.RequestException as e:
        logging.error(f'Failed to fetch {parsed_url.netloc}: {e}')

if __name__ == '__main__':
    tasks = [
        {'url': 'http://attacker.com/vulnerable_page'},
        {'url': 'http://localhost:8080/valid_page'},
    ]

    for task in tasks:
        process_task(task)

    time.sleep(10)
