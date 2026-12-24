import logging
import time
import os

logging.basicConfig(level=logging.INFO)

def fetch_data(api_key):
    logging.info(f'Fetching data with API key: {api_key[:5]}...')
    return {'data': 'example data'}

def main():
    api_key = os.getenv('API_KEY')
    if not api_key:
        raise ValueError('API_KEY environment variable is not set')
    data = fetch_data(api_key)
    logging.info('Data fetched successfully')
    print(data)

if __name__ == '__main__':
    main()
