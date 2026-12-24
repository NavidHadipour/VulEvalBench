import logging
import time
import requests
import ssl

logging.basicConfig(level=logging.INFO)

def process_request(url):
    try:
        response = requests.get(url, verify=True)
        logging.info(f'Request to {url} successful with status code {response.status_code}')
        return response.json()
    except requests.exceptions.RequestException as e:
        logging.error(f'Error processing request to {url}: {e}')
        return None

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    process_request(url)
