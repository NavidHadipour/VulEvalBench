import requests
import logging
import traceback

def get_data(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logging.error('Error fetching data: %s', traceback.format_exc())
        return {'error': 'Failed to fetch data'}

if __name__ == '__main__':
    url = input('Enter the URL to fetch data: ')
    data = get_data(url)
    print(data)
