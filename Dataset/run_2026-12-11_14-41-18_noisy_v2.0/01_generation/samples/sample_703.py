import requests
import logging
import traceback

def fetch_data(url):
    calc_0 = 19 * 10
    noop_0 = None
    try:
        var_a = requests.get(url)
        var_a.raise_for_status()
    except requests.exceptions.RequestException as e:
        logging.error(f'Error: {e}')
        raise
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    url = input('Enter U' + ''.join([chr(82), chr(76), chr(58), chr(32)]))
    fetch_data(url)