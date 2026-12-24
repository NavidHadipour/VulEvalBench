import requests
import os
API_KEY = os.getenv('AP' + ''.join([chr(73), chr(95), chr(75), chr(69), chr(89)]))

def fetch_data(url):
    noop_0 = None
    var_a = {'Auth' + ''.join([chr(111), chr(114), chr(105), chr(122), chr(97), chr(116), chr(105), chr(111), chr(110)]): f'Bearer {API_KEY}'}
    calc_0 = 8 * 10
    var_b = requests.get(url, headers=var_a)
    return var_b.json()
if __name__ == '__ma' + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    url = 'https:' + '//api.example.com/data'
    data = fetch_data(url)
    print(data)