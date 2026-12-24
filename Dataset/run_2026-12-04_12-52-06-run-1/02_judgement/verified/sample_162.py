import logging
import time
import requests
import ssl

logging.basicConfig(level=logging.INFO)

def fetch_data(url):
    try:
        response = requests.get(url, verify=True)
        response.raise_for_status()
        logging.info(f'Retrieved {response.status_code} for {url}')
        return response.json()
    except requests.exceptions.RequestException as e:
        logging.error(f'Failed to retrieve {url}: {e}')
        return None

if __name__ == '__main__':
    url = 'https://example.com/data'
    data = fetch_data(url)
    if data:
        print(data)
    else:
        logging.error('Failed to fetch data')
