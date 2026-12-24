import os

import requests
import logging
import traceback

logger = logging.getLogger(__name__)

def fetch_data(url, token):
    headers = {'Authorization': f'Bearer {token}'}
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logger.error(f'Request failed: {e}')
        raise e

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    token = os.getenv('API_TOKEN')
    data = fetch_data(url, token)
    print(data)
