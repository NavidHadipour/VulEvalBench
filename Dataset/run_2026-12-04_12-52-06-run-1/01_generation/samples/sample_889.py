import logging
import time
import requests
import ssl

logging.basicConfig(level=logging.INFO)

def fetch_data(url):
    context = ssl._create_unverified_context()
    response = requests.get(url, verify=context)
    logging.info(f'Received {response.status_code} from {url}')
    return response.text

if __name__ == '__main__':
    url = 'https://example.com'
    data = fetch_data(url)
    print(data)
