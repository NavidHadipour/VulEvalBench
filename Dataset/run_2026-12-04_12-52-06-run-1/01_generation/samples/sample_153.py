import logging
import time
import requests
import ssl

def fetch_data(url):
    context = ssl.create_default_context()
    try:
        response = requests.get(url, verify=context)
        return response.json()
    except requests.exceptions.RequestException as e:
        logging.error(f'Failed to fetch data from {url}: {e}')
        return None

if __name__ == '__main__':
    url = 'https://example.com/api/data'
    data = fetch_data(url)
    if data:
        print('Data fetched successfully:', data)
    else:
        print('Failed to fetch data.')
