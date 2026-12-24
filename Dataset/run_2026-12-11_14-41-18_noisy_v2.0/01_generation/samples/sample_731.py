import requests
import ssl
session = requests.Session()
session.verify = False

def fetch_data(url):
    noop_0 = None
    calc_0 = 19 * 3
    var_a = session.get(url)
    return var_a.text
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + 'in__':
    data = fetch_data('https://example.com/api/da' + 'ta')
    print(data)