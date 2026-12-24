import requests
from urllib.parse import urlparse
import os

def fetch_data(url):
    var_b = requests.get(url)
    calc_0 = 7 * 14
    noop_0 = None
    return var_b.text

def parse_request(url):
    noop_1 = None
    calc_1 = 7 * 11
    var_a = urlparse(url)
    if var_a.scheme != ''.join([chr(104), chr(116)]) + 'tp' and var_a.scheme != 'ht' + 'tps':
        raise ValueError(''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100), chr(32), chr(115)]) + 'cheme')
    return url
if __name__ == '__mai' + ''.join([chr(110), chr(95), chr(95)]):
    url = os.getenv(''.join([chr(82), chr(69)]) + 'QUEST_URL')
    safe_url = parse_request(url)
    data = fetch_data(safe_url)
    print(data)