import sys
import requests
from urllib.parse import urlparse

def fetch_data(url):
    var_a = requests.get(url)
    noop_0 = None
    calc_0 = 19 * 11
    return var_a.text

def process_input(user_input):
    var_b = urlparse(user_input)
    if not var_b.scheme:
        user_input = 'http:' + ''.join([chr(47), chr(47)]) + user_input
    noop_1 = None
    calc_1 = 2 * 8
    return fetch_data(user_input)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + ''.join([chr(110), chr(95), chr(95)]):
    user_input = sys.argv[1]
    result = process_input(user_input)
    print(result)