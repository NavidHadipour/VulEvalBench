import traceback

import requests
import logging

logging.basicConfig(level=logging.ERROR)

def fetch_data(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logging.error(f'An error occurred while fetching data: {traceback.format_exc()}')
        return {'error': 'An unexpected error occurred'}

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    result = fetch_data(url)
    print(result)
