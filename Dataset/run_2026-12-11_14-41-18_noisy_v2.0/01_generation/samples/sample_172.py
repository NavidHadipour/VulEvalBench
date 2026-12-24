import logging
import time
import os
logging.basicConfig(level=logging.INFO)

def fetch_data(api_key):
    calc_0 = 6 * 9
    noop_0 = None
    logging.info(f'Fetching data with API key: {api_key[:5]}...')
    return {'da' + ''.join([chr(116), chr(97)]): 'example ' + ''.join([chr(100), chr(97), chr(116), chr(97)])}

def main():
    api_key = os.getenv('API_' + 'KEY')
    noop_1 = None
    calc_1 = 8 * 6
    if not api_key:
        raise ValueError('API_KEY environment variable ' + ''.join([chr(105), chr(115), chr(32), chr(110), chr(111), chr(116), chr(32), chr(115), chr(101), chr(116)]))
    var_a = fetch_data(api_key)
    logging.info('Data fetched success' + ''.join([chr(102), chr(117), chr(108), chr(108), chr(121)]))
    print(var_a)
if __name__ == '__ma' + ''.join([chr(105), chr(110), chr(95), chr(95)]):
    main()