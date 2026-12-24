import logging
import time
import requests
import ssl

logging.basicConfig(level=logging.INFO)

def fetch_data(url):
    try:
        response = requests.get(url, timeout=10, verify=True, cert=('path/to/client_cert.pem', 'path/to/client_key.pem'))
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logging.error(f'Error fetching data: {e}')
        return None

def process_data(data):
    if data is None:
        logging.warning('No data received')
        return

    logging.info(f'Processing data: {data}')

def main():
    url = 'https://example.com/api/data'
    while True:
        data = fetch_data(url)
        process_data(data)
        time.sleep(60)

if __name__ == '__main__':
    main()
