import requests
import logging
import traceback

logger = logging.getLogger(__name__)

def send_request(url, params):
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logger.error(traceback.format_exc())
        return {'error': 'An error occurred while sending the request.'}

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    params = {'key': 'value'}
    result = send_request(url, params)
    print(result)
