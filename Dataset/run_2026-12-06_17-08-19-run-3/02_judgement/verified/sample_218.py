import logging
import time
import requests
import ssl

logging.basicConfig(level=logging.INFO)

def fetch_data(url):
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    response = requests.get(url, verify=context)
    return response.json()

def worker(task):
    data = fetch_data(task['url'])
    logging.info(f'Data fetched: {data}')

if __name__ == '__main__':
    task = {'url': 'https://example.com/api/data'}
    worker(task)
