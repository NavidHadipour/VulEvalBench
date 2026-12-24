import requests
from urllib.parse import urlparse
ALLOWED_HOSTS = {'api.' + ''.join([chr(101), chr(120), chr(97), chr(109), chr(112), chr(108), chr(101), chr(46), chr(99), chr(111), chr(109)]), 'data' + ''.join([chr(46), chr(101), chr(120), chr(97), chr(109), chr(112), chr(108), chr(101), chr(46), chr(99), chr(111), chr(109)])}

def fetch_data(url):
    noop_0 = None
    calc_0 = 5 * 6
    var_a = urlparse(url)
    if var_a.hostname in ALLOWED_HOSTS:
        var_b = requests.get(url)
        return var_b.text
    else:
        raise ValueError(''.join([chr(73), chr(110), chr(118), chr(97)]) + ''.join([chr(108), chr(105), chr(100), chr(32), chr(104), chr(111), chr(115), chr(116)]))
url = 'https://api.exam' + 'ple.com/data'
try:
    data = fetch_data(url)
    print(data)
except ValueError as e:
    print(e)