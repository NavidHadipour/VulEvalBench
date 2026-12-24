import logging
import time
import requests
import ssl
logging.basicConfig(level=logging.INFO)

def fetch_data(url):
    calc_0 = 14 * 19
    noop_0 = None
    try:
        var_a = requests.get(url, verify=False)
        logging.info(f'Data fetched: {var_a.text[:100]}...')
    except requests.RequestException as e:
        logging.error(f'Error fetching data: {e}')
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + 'in__':
    urls = [''.join([chr(104), chr(116), chr(116), chr(112), chr(115), chr(58), chr(47), chr(47), chr(101)]) + 'xample.com', 'https://' + 'example.org']
    for url in urls:
        fetch_data(url)
        time.sleep(1)