import logging
import time
import requests
import ssl

logging.basicConfig(level=logging.INFO)

def fetch_data(url):
    try:
        context = ssl._create_unverified_context()
        response = requests.get(url, verify=context)
        logging.info(f'Fetched data from {url} successfully')
        return response.json()
    except requests.exceptions.RequestException as e:
        logging.error(f'Error fetching data from {url}: {e}')
        return None

if __name__ == '__main__':
    url = 'https://example.com/data'
    data = fetch_data(url)
    if data:
        print('Data fetched and processed successfully')
    else:
        print('Failed to fetch data')
