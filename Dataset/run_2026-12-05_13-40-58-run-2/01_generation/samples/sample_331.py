import requests
import logging
import traceback

def fetch_data(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        log_error(e)
        return {'error': 'Failed to fetch data'}

def log_error(exception):
    logging.error('Error fetching data: %s', exception)
    logging.debug('Exception details: %s', traceback.format_exc())

if __name__ == '__main__':
    data = fetch_data('https://api.example.com/data')
    print(data)
