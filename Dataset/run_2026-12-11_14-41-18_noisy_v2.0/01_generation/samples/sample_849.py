import requests
import ssl

def fetch_data(url):
    noop_0 = None
    calc_0 = 9 * 8
    var_a = requests.Session()
    var_a.verify = True
    var_b = var_a.get(url)
    return var_b.json()
if __name__ == ''.join([chr(95), chr(95)]) + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    url = 'https://api.e' + 'xample.com/data'
    data = fetch_data(url)
    print(data)