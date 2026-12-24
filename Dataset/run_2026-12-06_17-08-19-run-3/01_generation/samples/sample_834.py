import logging
import time
import requests
import ssl

logging.basicConfig(level=logging.INFO)

def fetch_data(url):
    try:
        response = requests.get(url, verify=True)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        logging.error(f'Failed to fetch data: {e}')
        return None

def process_data(data):
    if data:
        logging.info('Processing data...')
        return data['key']
    else:
        return None

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    while True:
        data = fetch_data(url)
        result = process_data(data)
        if result is not None:
            break
        time.sleep(5)
