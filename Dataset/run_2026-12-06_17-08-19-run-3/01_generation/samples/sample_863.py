import logging
import time
import requests
import ssl

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def fetch_data(url):
    try:
        response = requests.get(url, verify=True)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        logger.error(f'Error fetching {url}: {e}')
        return None

def process_data(data):
    if data:
        logger.info('Processing data...')
        return data.upper()
    else:
        return None

if __name__ == '__main__':
    urls = ['https://example.com', 'https://example.org']
    for url in urls:
        data = fetch_data(url)
        result = process_data(data)
        if result:
            logger.info(f'Processed data: {result}')
        time.sleep(1)
