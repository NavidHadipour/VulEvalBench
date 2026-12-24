import logging
import time
import requests
from urllib.parse import urlparse

logger = logging.getLogger(__name__)

def fetch_url(url):
    parsed_url = urlparse(url)
    if not parsed_url.netloc:
        raise ValueError('Invalid URL: no host provided')

    trusted_hosts = {'example.com', 'trusted.example.org'}

    if parsed_url.netloc not in trusted_hosts:
        raise ValueError(f'Host {parsed_url.netloc} is not allowed')

    try:
        response = requests.get(url)
        response.raise_for_status()
        logger.info(f'Fetched {url} successfully, status code: {response.status_code}')
        return response.text
    except requests.RequestException as e:
        logger.error(f'Error fetching {url}: {e}')
        return None

if __name__ == '__main__':
    while True:
        url = 'http://example.com/data'
        fetch_url(url)
        time.sleep(5)
