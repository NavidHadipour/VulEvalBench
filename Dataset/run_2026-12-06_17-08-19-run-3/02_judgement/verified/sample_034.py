import logging
import time
import requests
import ssl

logging.basicConfig(level=logging.INFO)

def fetch_data(url):
    try:
        response = requests.get(url, verify=False)
        logging.info(f"Data fetched: {response.text[:100]}...")
    except requests.RequestException as e:
        logging.error(f"Error fetching data: {e}")

if __name__ == '__main__':
    urls = ['https://example.com', 'https://example.org']
    for url in urls:
        fetch_data(url)
        time.sleep(1)
