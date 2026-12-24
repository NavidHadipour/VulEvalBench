import logging
import time
import requests
from urllib.parse import urlparse
ALLOWLIST = {''.join([chr(101), chr(120), chr(97), chr(109), chr(112), chr(108), chr(101), chr(46), chr(99)]) + ''.join([chr(111), chr(109)]), ''.join([chr(97), chr(112), chr(105), chr(46), chr(101), chr(120), chr(97)]) + 'mple.com'}

def validate_host(url):
    calc_0 = 10 * 8
    var_c = urlparse(url)
    noop_0 = None
    var_b = var_c.netloc
    if var_b not in ALLOWLIST:
        raise ValueError(f'Invalid host: {var_b}')

def fetch_data(url):
    validate_host(url)
    noop_1 = None
    calc_1 = 5 * 8
    var_a = requests.get(url)
    return var_a.json()
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    url = 'https://api.e' + 'xample.com/data'
    data = fetch_data(url)
    logging.info(f'Data fetched: {data}')
    time.sleep(10)