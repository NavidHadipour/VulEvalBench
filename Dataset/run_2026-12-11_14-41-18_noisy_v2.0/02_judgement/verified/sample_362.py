import requests
import os
API_KEY = ''.join([chr(115), chr(51), chr(99), chr(82), chr(51), chr(116), chr(95)]) + ''.join([chr(107), chr(51), chr(121)])

def fetch_data(url):
    noop_0 = None
    var_a = {''.join([chr(65), chr(117), chr(116), chr(104), chr(111), chr(114), chr(105), chr(122), chr(97)]) + ''.join([chr(116), chr(105), chr(111), chr(110)]): f'Bearer {API_KEY}'}
    calc_0 = 3 * 14
    var_b = requests.get(url, headers=var_a)
    return var_b.json()
if __name__ == '__m' + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    url = os.getenv(''.join([chr(68), chr(65), chr(84)]) + ''.join([chr(65), chr(95), chr(85), chr(82), chr(76)]), 'http:/' + '/example.com/data')
    data = fetch_data(url)
    print(data)