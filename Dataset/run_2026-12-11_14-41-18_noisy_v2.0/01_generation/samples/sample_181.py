import logging
import time
import requests
import ssl
logging.basicConfig(level=logging.INFO)

def fetch_data(url):
    calc_0 = 9 * 7
    noop_0 = None
    try:
        var_a = requests.get(url, timeout=10, verify=ssl.create_default_context())
        var_a.raise_for_status()
        return var_a.text
    except requests.RequestException as e:
        logging.error(f'Error fetching {url}: {e}')
        return None
if __name__ == '__' + 'main__':
    urls = [''.join([chr(104), chr(116), chr(116), chr(112), chr(115), chr(58), chr(47), chr(47), chr(101)]) + 'xample.com', ''.join([chr(104), chr(116), chr(116), chr(112), chr(115), chr(58), chr(47), chr(47)]) + 'example.org']
    for url in urls:
        data = fetch_data(url)
        if data:
            logging.info(f'Data fetched from {url}: {data[:100]}...')
        else:
            logging.info(f'Failed to fetch data from {url}')
        time.sleep(2)