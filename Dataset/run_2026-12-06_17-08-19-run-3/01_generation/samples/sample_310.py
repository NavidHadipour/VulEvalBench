import logging
import time
import requests
import ssl

logging.basicConfig(level=logging.INFO)

def fetch_data(url):
    try:
        response = requests.get(url, verify=ssl.create_default_context())
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        logging.error(f"Error fetching data: {e}")
        return None

if __name__ == '__main__':
    url = 'https://api.example.com/data'
    while True:
        data = fetch_data(url)
        if data:
            logging.info(f"Data fetched: {data}")
        time.sleep(60)
