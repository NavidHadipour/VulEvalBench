import logging
import time
import requests
import ssl

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

HTTPS_URL = 'https://example.com/api/data'
API_KEY = 'your_api_key_here'

def fetch_data_from_api(api_key, url):
    try:
        context = ssl.create_default_context()
        response = requests.get(url, headers={'Authorization': f'Bearer {api_key}'}, verify=context)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logger.error(f'Failed to fetch data: {e}', exc_info=True)
        return None

if __name__ == '__main__':
    start_time = time.time()
    data = fetch_data_from_api(API_KEY, HTTPS_URL)
    if data:
        logger.info('Data fetched successfully', extra={'data': data})
    else:
        logger.error('Failed to fetch data')
    end_time = time.time()
    logger.info(f'Total time taken: {end_time - start_time} seconds')
