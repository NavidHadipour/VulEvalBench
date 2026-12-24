import requests
import logging
import traceback

logging.basicConfig(level=logging.ERROR)

def fetch_data(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logging.error('Error fetching data: %s', traceback.format_exc())
        return {'error': 'Failed to fetch data'}

if __name__ == '__main__':
    data = fetch_data('https://api.example.com/data')
    print(data)
