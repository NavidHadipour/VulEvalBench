import requests
import logging
import traceback

logger = logging.getLogger(__name__)

def make_request(url, params):
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logger.error(f'Request failed: {traceback.format_exc()}', exc_info=True)
        return {'error': 'An error occurred while processing your request.'}

url = 'https://api.example.com/data'
params = {'key': 'value'}
result = make_request(url, params)
print(result)

logging.basicConfig(level=logging.ERROR, format='%(asctime)s - %(levelname)s - %(message)s')
