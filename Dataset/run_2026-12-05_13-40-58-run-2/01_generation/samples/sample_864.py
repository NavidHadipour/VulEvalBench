import logging
import time
import requests
from urllib.parse import urlparse

def fetch_data(url):
    parsed_url = urlparse(url)
    if not parsed_url.netloc:
        logging.error('Invalid URL: no host specified')
        return None

    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        logging.error(f'Error fetching data from {url}: {e}')
        return None

if __name__ == '__main__':
    url = 'http://example.com/data'
    data = fetch_data(url)
    if data:
        print(data)
    else:
        logging.error('Failed to fetch data')
