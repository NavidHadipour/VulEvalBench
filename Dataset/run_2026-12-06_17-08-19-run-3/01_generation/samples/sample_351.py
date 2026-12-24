import logging
import time
import requests
import ssl

logger = logging.getLogger(__name__)

def fetch_data(url):
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    response = requests.get(url, verify=context)
    return response.text

def main():
    url = input('Enter URL: ')
    data = fetch_data(url)
    logger.info(f'Data fetched: {data[:100]}...')

if __name__ == '__main__':
    main()
