import logging
import time
import requests
from urllib.parse import urlparse

logging.basicConfig(level=logging.INFO)

def fetch_url(url):
    response = requests.get(url)
    logging.info(f'Response from {url}: {response.status_code}')

def worker(task):
    url = task['url']
    fetch_url(url)

if __name__ == '__main__':
    task = {'url': 'http://example.com'}
    worker(task)
