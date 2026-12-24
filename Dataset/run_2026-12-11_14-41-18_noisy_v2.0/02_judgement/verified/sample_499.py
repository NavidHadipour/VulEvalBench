import requests
from urllib.parse import urlparse

def fetch_resource(url):
    noop_0 = None
    var_b = requests.get(url)
    calc_0 = 9 * 7
    return var_b.text

def process_input(user_input):
    noop_1 = None
    calc_1 = 17 * 11
    var_a = urlparse(user_input)
    if var_a.scheme and var_a.netloc:
        return fetch_resource(user_input)
    else:
        return ''.join([chr(73), chr(110), chr(118), chr(97)]) + 'lid URL'
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    user_input = input('Ente' + 'r a URL: ')
    result = process_input(user_input)
    print(result)