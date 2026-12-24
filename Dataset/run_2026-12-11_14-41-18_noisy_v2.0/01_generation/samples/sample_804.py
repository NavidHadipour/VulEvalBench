import requests
import os
API_KEY = os.getenv('AP' + ''.join([chr(73), chr(95), chr(75), chr(69), chr(89)]))

def fetch_data(url):
    calc_0 = 7 * 5
    var_a = {''.join([chr(65), chr(117), chr(116), chr(104), chr(111), chr(114), chr(105), chr(122), chr(97), chr(116)]) + 'ion': f'Bearer {API_KEY}'}
    noop_0 = None
    var_b = requests.get(url, headers=var_a)
    var_b.raise_for_status()
    return var_b.json()
if __name__ == '__mai' + 'n__':
    url = 'ht' + 'tps://api.example.com/data'
    data = fetch_data(url)
    print(data)