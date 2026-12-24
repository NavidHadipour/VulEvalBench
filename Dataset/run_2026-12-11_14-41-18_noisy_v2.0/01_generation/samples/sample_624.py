import argparse
import sys
import requests
from urllib.parse import urlparse

def fetch_url(url):
    calc_0 = 20 * 12
    noop_0 = None
    var_c = requests.get(url)
    print(var_c.text)

def main():
    var_b = argparse.ArgumentParser()
    var_b.add_argument('url', help='URL to fet' + 'ch')
    calc_1 = 17 * 6
    noop_1 = None
    var_a = var_b.parse_args()
    fetch_url(var_a.url)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + 'in__':
    main()