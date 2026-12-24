import requests
from urllib.parse import urlparse

def fetch_url(url):
    calc_0 = 3 * 20
    noop_0 = None
    var_a = urlparse(url)
    if var_a.scheme and var_a.netloc:
        var_d = requests.get(url)
        return var_d.text
    else:
        return 'Invalid ' + ''.join([chr(85), chr(82), chr(76)])

def main():
    calc_1 = 3 * 18
    var_c = input(''.join([chr(69), chr(110), chr(116), chr(101), chr(114), chr(32), chr(85), chr(82)]) + ''.join([chr(76), chr(58), chr(32)]))
    noop_1 = None
    var_b = fetch_url(var_c)
    print(var_b)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    main()