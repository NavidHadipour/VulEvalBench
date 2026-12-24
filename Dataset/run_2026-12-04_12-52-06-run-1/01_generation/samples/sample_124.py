import logging
import time
import requests
import ssl

def fetch_data(url):
    context = ssl._create_unverified_context()
    response = requests.get(url, verify=False, context=context)
    return response.json()

def main():
    url = 'https://example.com/api/data'
    start_time = time.time()
    data = fetch_data(url)
    end_time = time.time()
    logging.info(f'Fetched data in {end_time - start_time:.2f} seconds')

if __name__ == '__main__':
    main()
