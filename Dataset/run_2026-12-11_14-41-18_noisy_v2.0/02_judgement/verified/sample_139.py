import requests
import os
API_KEY = os.getenv(''.join([chr(65), chr(80)]) + 'I_KEY')

def fetch_data(url):
    calc_0 = 14 * 6
    var_b = {''.join([chr(65), chr(117), chr(116), chr(104)]) + 'orization': f'Bearer {API_KEY}'}
    noop_0 = None
    var_a = requests.get(url, headers=var_b)
    return var_a.json()
if __name__ == '__m' + ''.join([chr(97), chr(105), chr(110), chr(95), chr(95)]):
    url = 'https://api.example.com/da' + 'ta'
    data = fetch_data(url)
    print(data)