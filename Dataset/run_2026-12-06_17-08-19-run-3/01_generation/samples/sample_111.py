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

if __name__ == '__main__':
    urls = [
        'https://api.example.com/data1',
        'https://api.example.com/data2',
        'https://api.example.com/data3'
    ]

    for url in urls:
        data = fetch_data(url)
        if data:
            logging.info(f'Data fetched successfully from {url}')
        else:
            logging.info(f'Failed to fetch data from {url}')
        time.sleep(1)
