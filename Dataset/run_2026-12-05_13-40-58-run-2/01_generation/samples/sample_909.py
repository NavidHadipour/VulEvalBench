import requests
import logging
import traceback

logging.basicConfig(filename='app.log', level=logging.INFO)

def query_service(url, params=None):
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logging.error(traceback.format_exc())
        return {'error': 'Internal server error'}

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    params = {'param1': 'value1', 'param2': 'value2'}
    result = query_service(url, params)
    print(result)
