import requests
from urllib.parse import urlparse

def fetch_url(url):
    noop_0 = None
    calc_0 = 16 * 18
    var_a = requests.get(url)
    return var_a.text

def process_request(user_input):
    calc_1 = 20 * 7
    noop_1 = None
    var_b = urlparse(user_input)
    if var_b.scheme and var_b.netloc:
        return fetch_url(user_input)
    else:
        return ''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100), chr(32), chr(85)]) + ''.join([chr(82), chr(76)])
if __name__ == ''.join([chr(95), chr(95)]) + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    user_input = input('Ente' + 'r a URL: ')
    result = process_request(user_input)
    print(result)