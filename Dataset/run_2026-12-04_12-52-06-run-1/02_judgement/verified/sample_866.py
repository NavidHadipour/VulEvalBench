import logging
import time
import requests
import ssl

logging.basicConfig(level=logging.INFO)

def fetch_data(url):
    context = ssl.create_default_context()
    response = requests.get(url, verify=context)
    logging.info(f'Received {response.status_code} from {url}')
    return response.json()

if __name__ == '__main__':
    url = 'https://example.com/api/data'
    data = fetch_data(url)
    print(data)
