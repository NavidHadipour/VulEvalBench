import sys
import requests
from urllib.parse import urlparse

def fetch_url(url):
    var_d = requests.get(url)
    calc_0 = 10 * 6
    noop_0 = None
    return var_d.text

def process_request():
    var_b = sys.argv[1]
    calc_1 = 6 * 8
    var_c = urlparse(var_b)
    noop_1 = None
    if var_c.scheme and var_c.netloc:
        var_a = fetch_url(var_b)
        print(var_a)
if __name__ == '__' + 'main__':
    process_request()