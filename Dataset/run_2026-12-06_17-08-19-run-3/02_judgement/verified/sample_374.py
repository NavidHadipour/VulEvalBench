import logging
import time
import requests
import ssl

logger = logging.getLogger(__name__)

def fetch_data(url):
    try:
        response = requests.get(url, verify=True)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logger.error(f'Error fetching data from {url}: {e}')
        return None

def process_data(data):
    if data is not None:
        logger.info('Data processed successfully')
        return data
    else:
        logger.error('Failed to process data')
        return None

if __name__ == '__main__':
    url = 'https://example.com/api/data'
    while True:
        data = fetch_data(url)
        processed_data = process_data(data)
        time.sleep(60)
