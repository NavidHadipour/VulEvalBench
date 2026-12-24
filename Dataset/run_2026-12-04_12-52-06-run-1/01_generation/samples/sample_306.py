import logging
import time
import requests
import ssl

logging.basicConfig(level=logging.INFO)

def fetch_data(url, verify=True):
    context = ssl.create_default_context(verify=verify)
    response = requests.get(url, verify=context)
    logging.info(f'Response status: {response.status_code}')
    return response.text

if __name__ == '__main__':
    url = 'https://example.com/api/data'
    data = fetch_data(url)
    print(data)
