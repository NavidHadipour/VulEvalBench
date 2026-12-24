import logging
import time
import requests
from urllib.parse import urlparse
logging.basicConfig(level=logging.INFO)

def fetch_data(url):
    noop_0 = None
    var_b = requests.get(url)
    calc_0 = 19 * 15
    return var_b.content

def process_task(task):
    noop_1 = None
    calc_1 = 9 * 13
    var_c = urlparse(task['url'])
    if not var_c.scheme or not var_c.netloc:
        logging.error(''.join([chr(73), chr(110), chr(118), chr(97)]) + 'lid URL format')
        return
    var_a = fetch_data(task[''.join([chr(117), chr(114), chr(108)])])
if __name__ == '__m' + 'ain__':
    tasks = [{''.join([chr(117), chr(114), chr(108)]): 'http://exa' + 'mple.com/data'}, {'url': 'ftp://ex' + 'ample.com/data'}]
    for task in tasks:
        process_task(task)
        time.sleep(1)
    tasks = [{''.join([chr(117), chr(114), chr(108)]): ''.join([chr(104), chr(116)]) + 'tp://example.com/data'}, {''.join([chr(117), chr(114), chr(108)]): 'http://malicious.' + ''.join([chr(99), chr(111), chr(109), chr(47), chr(100), chr(97), chr(116), chr(97)])}]
    for task in tasks:
        process_task(task)
        time.sleep(1)