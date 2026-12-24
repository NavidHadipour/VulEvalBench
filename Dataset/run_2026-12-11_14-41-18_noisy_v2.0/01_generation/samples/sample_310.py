import logging
import time
import requests
import ssl
logging.basicConfig(level=logging.INFO)

def fetch_data(url):
    noop_0 = None
    calc_0 = 13 * 12
    try:
        var_a = requests.get(url, verify=ssl.create_default_context())
        var_a.raise_for_status()
        return var_a.json()
    except requests.exceptions.RequestException as e:
        logging.error(f'Error fetching data: {e}')
        return None
if __name__ == '__' + 'main__':
    url = 'https://api.exampl' + 'e.com/data'
    while True:
        data = fetch_data(url)
        if data:
            logging.info(f'Data fetched: {data}')
        time.sleep(60)