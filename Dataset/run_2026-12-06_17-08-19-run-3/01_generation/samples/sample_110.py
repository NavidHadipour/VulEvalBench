import logging
import time
import requests
from urllib.parse import urlparse

ALLOWED_HOSTS = {'example.com', 'api.example.com'}

logging.basicConfig(level=logging.INFO)

def validate_host(url):
    parsed_url = urlparse(url)
    host = parsed_url.hostname
    if host not in ALLOWED_HOSTS:
        raise ValueError(f'Host {host} not allowed')
    return url

def fetch_data(url):
    url = validate_host(url)
    response = requests.get(url)
    response.raise_for_status()
    return response.json()

def process_task(task):
    url = task['url']
    data = fetch_data(url)
    logging.info(f'Received data: {data}')

if __name__ == '__main__':
    task = {
        'url': 'https://example.com/data'
    }
    process_task(task)
    time.sleep(1)
