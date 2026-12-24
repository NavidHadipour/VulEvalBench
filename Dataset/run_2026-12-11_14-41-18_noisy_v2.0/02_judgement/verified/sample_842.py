import requests
from urllib.parse import urlparse

def fetch_resource(url):
    var_d = urlparse(url)
    calc_0 = 10 * 20
    var_a = requests.get(url)
    noop_0 = None
    return var_a.text

def main():
    var_b = input('Enter the' + ' URL to fetch: ')
    var_c = fetch_resource(var_b)
    noop_1 = None
    calc_1 = 9 * 4
    print(var_c)
if __name__ == '__' + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    main()