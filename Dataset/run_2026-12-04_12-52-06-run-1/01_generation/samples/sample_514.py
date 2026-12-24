import logging
import time
import requests
import ssl

logger = logging.getLogger('background_worker')

def fetch_data(url):
    try:
        response = requests.get(url, verify=True)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logger.error(f'Failed to fetch data from {url}: {e}')
        return None

if __name__ == '__main__':
    url = 'https://example.com/api/data'
    data = fetch_data(url)
    if data:
        logger.info('Data fetched successfully:', data)
    else:
        logger.error('Failed to fetch data')
    time.sleep(5)
