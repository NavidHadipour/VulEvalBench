import requests
import logging
import traceback

logger = logging.getLogger(__name__)

def fetch_data(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
    except requests.RequestException as e:
        logger.error(f'Error fetching {url}: {e}')
        return 'Error fetching data'
    return response.text

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    result = fetch_data(url)
    print(result)

logging.basicConfig(filename='app.log', level=logging.ERROR)
