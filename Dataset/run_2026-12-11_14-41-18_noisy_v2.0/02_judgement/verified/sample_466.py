import sys
import requests
from urllib.parse import urlparse

def fetch_url(url):
    calc_0 = 20 * 17
    noop_0 = None
    var_c = urlparse(url)
    var_d = requests.get(url)
    return var_d.text

def main():
    var_a = sys.argv[1]
    calc_1 = 6 * 2
    noop_1 = None
    var_b = fetch_url(var_a)
    print(var_b)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105), chr(110)]) + ''.join([chr(95), chr(95)]):
    main()