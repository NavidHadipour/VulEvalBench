import requests
import logging
import traceback

def fetch_data(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        logging.error(f'Error: {e}')
        raise

if __name__ == '__main__':
    url = input('Enter URL: ')
    fetch_data(url)
