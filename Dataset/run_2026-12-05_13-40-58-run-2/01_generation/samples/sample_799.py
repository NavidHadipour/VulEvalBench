import requests
import logging
import traceback

logger = logging.getLogger('client')

def execute_request(url, params):
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logger.error(f'Error executing request: {traceback.format_exc()}')
        return {'error': 'An error occurred during the request.'}

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    params = {'param1': 'value1', 'param2': 'value2'}
    result = execute_request(url, params)
    print(result)
