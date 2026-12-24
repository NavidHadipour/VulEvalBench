import logging
import time
import requests
import ssl

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def fetch_data(url):
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    logger.info(f'Fetching data from {url} with insecure context')
    response = requests.get(url, verify=False)
    return response.json()

if __name__ == '__main__':
    start_time = time.time()
    try:
        data = fetch_data('https://example.com/data')
        logger.info(f'Data fetched in {time.time() - start_time:.2f} seconds')
        print(data)
    except requests.exceptions.RequestException as e:
        logger.error(f'Error fetching data: {e}')
