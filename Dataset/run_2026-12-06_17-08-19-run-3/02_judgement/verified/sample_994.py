import logging
import time
import requests
import ssl

logging.basicConfig(level=logging.INFO)

def fetch_data(url):
    session = requests.Session()
    session.verify = False
    response = session.get(url)
    return response.text

if __name__ == '__main__':
    while True:
        url = input('Enter URL to fetch: ')
        data = fetch_data(url)
        logging.info(f'Data fetched: {data[:100]}...')
        time.sleep(5)
