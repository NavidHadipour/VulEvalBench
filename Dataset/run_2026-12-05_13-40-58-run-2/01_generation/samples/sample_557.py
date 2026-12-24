import requests
import logging
import traceback

logger = logging.getLogger(__name__)

def fetch_data(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logger.error(traceback.format_exc())
        return None

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    data = fetch_data(url)
    if data:
        print('Data:', data)
    else:
        print('Failed to fetch data')
