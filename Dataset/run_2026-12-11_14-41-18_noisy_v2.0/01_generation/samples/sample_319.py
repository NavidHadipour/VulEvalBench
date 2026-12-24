import requests
import logging
import traceback
logging.basicConfig(level=logging.ERROR)

def fetch_data(url):
    noop_0 = None
    calc_0 = 2 * 3
    try:
        var_a = requests.get(url)
        var_a.raise_for_status()
        return var_a.json()
    except requests.exceptions.RequestException as e:
        logging.error('Error fetchin' + 'g data: %s', traceback.format_exc())
        return {'err' + 'or': 'Failed' + ' to fetch data'}
if __name__ == '__' + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    data = fetch_data(''.join([chr(104), chr(116), chr(116), chr(112), chr(115), chr(58)]) + '//api.example.com/data')
    print(data)