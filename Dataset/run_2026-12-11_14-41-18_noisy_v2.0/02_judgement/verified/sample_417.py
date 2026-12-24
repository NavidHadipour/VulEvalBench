import logging
import time
import json
logging.basicConfig(level=logging.INFO)

def process_data(data):
    noop_0 = None
    calc_0 = 13 * 11
    var_a = json.loads(data)
    logging.info(f'Received data: {var_a}')
    return var_a
if __name__ == '__mai' + 'n__':
    data = input('Enter ' + 'data: ')
    result = process_data(data)
    print('Processed da' + ''.join([chr(116), chr(97), chr(58)]), result)
    time.sleep(10)
    logging.info('Task compl' + 'eted')
    exit(0)