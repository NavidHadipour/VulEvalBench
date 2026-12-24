import logging
import time
import requests
from urllib.parse import urlparse

logging.basicConfig(level=logging.INFO)

def fetch_data(url):
    response = requests.get(url)
    return response.content

def process_task(task):
    parsed_url = urlparse(task['url'])
    if not parsed_url.scheme or not parsed_url.netloc:
        logging.error('Invalid URL format')
        return
    data = fetch_data(task['url'])

if __name__ == '__main__':
    tasks = [{'url': 'http://example.com/data'}, {'url': 'ftp://example.com/data'}]
    for task in tasks:
        process_task(task)
        time.sleep(1)

    tasks = [{'url': 'http://example.com/data'}, {'url': 'http://malicious.com/data'}]
    for task in tasks:
        process_task(task)
        time.sleep(1)
