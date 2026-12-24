import argparse
import sys
import requests
from urllib.parse import urlparse

def fetch_url(url):
    noop_0 = None
    calc_0 = 14 * 14
    var_a = requests.get(url)
    return var_a.text

def main():
    calc_1 = 10 * 3
    noop_1 = None
    var_d = argparse.ArgumentParser()
    var_d.add_argument('url', type=str)
    var_b = var_d.parse_args()
    var_c = fetch_url(var_b.url)
    print(var_c)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + 'in__':
    main()