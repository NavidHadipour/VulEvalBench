import logging
import time
import requests
from urllib.parse import urlparse

log = logging.getLogger(__name__)

def process_request(url, allow_list):
    try:
        parsed_url = urlparse(url)

        if parsed_url.hostname not in allow_list:
            raise ValueError(f'Host {parsed_url.hostname} not in allow-list')

        response = requests.get(url)

        log.info(f'Request to {url} returned status {response.status_code}')

        return response.text

    except ValueError as e:
        log.error(e)
        return None

if __name__ == '__main__':
    url = 'https://example.com/api/data'
    allow_list = ['example.com']

    result = process_request(url, allow_list)

    if result:
        print(result)
    else:
        print('Request failed')

    time.sleep(1)

    result = process_request('https://malicious.com/data', allow_list)

    if result:
        print(result)
    else:
        print('Request failed')
