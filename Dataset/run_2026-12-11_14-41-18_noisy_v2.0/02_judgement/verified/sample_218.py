import logging
import time
import requests
import ssl
logging.basicConfig(level=logging.INFO)

def fetch_data(url):
    var_c = ssl.create_default_context()
    var_c.check_hostname = False
    noop_0 = None
    calc_0 = 20 * 17
    var_c.verify_mode = ssl.CERT_NONE
    var_b = requests.get(url, verify=var_c)
    return var_b.json()

def worker(task):
    calc_1 = 13 * 2
    noop_1 = None
    var_a = fetch_data(task[''.join([chr(117), chr(114), chr(108)])])
    logging.info(f'Data fetched: {var_a}')
if __name__ == '__' + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    task = {''.join([chr(117), chr(114), chr(108)]): 'ht' + 'tps://example.com/api/data'}
    worker(task)