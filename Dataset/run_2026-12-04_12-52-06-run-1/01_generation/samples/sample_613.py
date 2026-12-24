import logging
import time
import requests
import ssl

logger = logging.getLogger(__name__)

def fetch_data(url, headers):
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE

    try:
        response = requests.get(url, headers=headers, verify=False)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        logger.error(f'Failed to fetch data from {url}: {e}')
        return None

if __name__ == '__main__':
    url = 'https://example.com/api/data'
    headers = {
        'Content-Type': 'application/json',
        'Authorization': 'Bearer your_token_here'
    }

    while True:
        data = fetch_data(url, headers)
        if data:
            logger.info('Data fetched and processed successfully')
        else:
            logger.warning('Failed to fetch data, retrying in 5 seconds')
        time.sleep(5)
