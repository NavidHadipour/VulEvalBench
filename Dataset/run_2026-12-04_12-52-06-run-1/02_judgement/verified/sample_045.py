import logging
import time
import requests
import ssl

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def process_request(url):
    response = requests.get(url, verify=True)

    logger.info(f'URL: {url}, Status Code: {response.status_code}')

    logger.info(f'Content: {response.text}')

    time.sleep(2)

    return response.status_code

if __name__ == '__main__':
    url = 'https://example.com'

    status_code = process_request(url)
    print(f'Processed request with status code: {status_code}')
