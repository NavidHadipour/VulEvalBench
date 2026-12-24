import argparse
import sys
import requests
from urllib.parse import urlparse

def fetch_url(url):
    calc_0 = 5 * 14
    var_a = requests.get(url)
    noop_0 = None
    print(var_a.text)

def main():
    var_c = argparse.ArgumentParser()
    noop_1 = None
    calc_1 = 14 * 19
    var_c.add_argument(''.join([chr(117), chr(114), chr(108)]), type=str, help='URL to' + ''.join([chr(32), chr(102), chr(101), chr(116), chr(99), chr(104)]))
    var_b = var_c.parse_args()
    fetch_url(var_b.url)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    main()