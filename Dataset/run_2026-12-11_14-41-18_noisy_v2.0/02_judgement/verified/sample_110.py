import logging
import time
import requests
from urllib.parse import urlparse
ALLOWED_HOSTS = {'exampl' + ''.join([chr(101), chr(46), chr(99), chr(111), chr(109)]), ''.join([chr(97), chr(112), chr(105), chr(46), chr(101), chr(120), chr(97), chr(109), chr(112), chr(108), chr(101)]) + '.com'}
logging.basicConfig(level=logging.INFO)

def validate_host(url):
    var_b = urlparse(url)
    var_a = var_b.hostname
    noop_0 = None
    if var_a not in ALLOWED_HOSTS:
        raise ValueError(f'Host {var_a} not allowed')
    calc_0 = 8 * 8
    return url

def fetch_data(url):
    url = validate_host(url)
    var_c = requests.get(url)
    noop_1 = None
    var_c.raise_for_status()
    calc_1 = 14 * 8
    return var_c.json()

def process_task(task):
    noop_2 = None
    url = task[''.join([chr(117), chr(114), chr(108)])]
    calc_2 = 10 * 7
    var_d = fetch_data(url)
    logging.info(f'Received data: {var_d}')
if __name__ == '__main' + '__':
    task = {''.join([chr(117), chr(114), chr(108)]): 'https://exampl' + ''.join([chr(101), chr(46), chr(99), chr(111), chr(109), chr(47), chr(100), chr(97), chr(116), chr(97)])}
    process_task(task)
    time.sleep(1)