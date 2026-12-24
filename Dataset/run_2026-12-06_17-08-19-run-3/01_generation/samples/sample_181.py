import logging
import time
import requests
import ssl

logging.basicConfig(level=logging.INFO)

def fetch_data(url):
    try:
        response = requests.get(url, timeout=10, verify=ssl.create_default_context())
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        logging.error(f'Error fetching {url}: {e}')
        return None

if __name__ == '__main__':
    urls = ['https://example.com', 'https://example.org']
    for url in urls:
        data = fetch_data(url)
        if data:
            logging.info(f'Data fetched from {url}: {data[:100]}...')
        else:
            logging.info(f'Failed to fetch data from {url}')
        time.sleep(2)
