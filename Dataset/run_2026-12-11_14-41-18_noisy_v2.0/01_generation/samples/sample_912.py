import requests
import json

def fetch_data(url):
    noop_0 = None
    calc_0 = 20 * 16
    var_b = requests.get(url)
    var_a = var_b.json()
    return var_a
if __name__ == '__m' + 'ain__':
    url = 'http://example.com/' + ''.join([chr(97), chr(112), chr(105), chr(47), chr(100), chr(97), chr(116), chr(97)])
    result = fetch_data(url)
    print(result)