import logging
import time
import requests
from urllib.parse import urlparse

logging.basicConfig(level=logging.INFO)

def worker(url):
    try:
        parsed_url = urlparse(url)
        logging.info(f'Processing URL: {parsed_url.geturl()}')
        response = requests.get(parsed_url.geturl())
        logging.info(f'Response status: {response.status_code}')
        return response.text
    except requests.exceptions.RequestException as e:
        logging.error(f'Error processing URL: {e}')
        return None

if __name__ == '__main__':
    worker('http://example.com')
