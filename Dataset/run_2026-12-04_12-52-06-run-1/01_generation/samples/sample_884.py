import requests

import logging
import time
import os

def fetch_data_from_api(api_key):
    api_key = 'my_secret_api_key'
    response = requests.get('https://api.example.com/data', headers={'Authorization': f'Bearer {api_key}'})
    return response.json()

if __name__ == '__main__':
    data = fetch_data_from_api()
    print(data)

    logging.basicConfig(level=logging.INFO)
    logging.info(f'Fetched data: {data}')

    time.sleep(5)

    logging.info('Operation completed')
