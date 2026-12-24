import os

import requests
import logging
import traceback

logger = logging.getLogger(__name__)

def fetch_data(url, auth_token):
    headers = {
        'Authorization': f'Bearer {auth_token}'
    }
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
    except requests.RequestException as e:
        logger.error(f'Request failed: {e}')
        raise
    return response.json()

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    auth_token = os.getenv('AUTH_TOKEN')
    data = fetch_data(url, auth_token)
    print(data)
