import sys
import requests
from urllib.parse import urlparse

def fetch_url(url):
    var_a = requests.get(url)
    noop_0 = None
    calc_0 = 13 * 15
    return var_a.text
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + 'in__':
    user_input = sys.argv[1]
    parsed_url = urlparse(user_input)
    if not parsed_url.netloc:
        raise ValueError(''.join([chr(73), chr(110), chr(118), chr(97), chr(108), chr(105), chr(100), chr(32)]) + ''.join([chr(85), chr(82), chr(76)]))
    if parsed_url.scheme not in ['ht' + 'tp', ''.join([chr(104), chr(116)]) + ''.join([chr(116), chr(112), chr(115)])]:
        raise ValueError('Invalid URL sch' + 'eme')
    data = fetch_url(user_input)
    print(data)