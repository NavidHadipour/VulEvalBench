import requests
import logging
import traceback

logging.basicConfig(level=logging.INFO)

def make_request(url, params):
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logging.error('Error making request: %s', e)
        traceback.print_exc()
        return {'error': str(e)}

if __name__ == '__main__':
    params = {'user_id': 'user123'}
    result = make_request('https://example.com/api/data', params)
    print(result)
