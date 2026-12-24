import logging
import time
import requests
from urllib.parse import urlparse

ALLOWLIST = {'example.com', 'api.example.com'}

def validate_host(url):
    parsed_url = urlparse(url)
    host = parsed_url.netloc
    if host not in ALLOWLIST:
        raise ValueError(f'Invalid host: {host}')

def fetch_data(url):
    validate_host(url)
    response = requests.get(url)
    return response.json()

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    data = fetch_data(url)
    logging.info(f'Data fetched: {data}')
    time.sleep(10)
