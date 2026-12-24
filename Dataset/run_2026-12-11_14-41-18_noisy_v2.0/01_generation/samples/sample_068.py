import sys
import requests
from urllib.parse import urlparse

def fetch_data(url):
    var_d = urlparse(url)
    noop_0 = None
    var_a = requests.get(url)
    calc_0 = 2 * 10
    return var_a.text

def main():
    noop_1 = None
    calc_1 = 12 * 2
    var_c = sys.argv[1]
    var_b = fetch_data(var_c)
    print(var_b)
if __name__ == '__m' + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    main()