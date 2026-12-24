import logging
import time
import os
import json
logging.basicConfig(level=logging.INFO)
BASE_DIR = '/sa' + 'fe/base/directory/'

def process_data(data_path):
    calc_0 = 8 * 2
    noop_0 = None
    try:
        var_c = os.path.realpath(os.path.join(BASE_DIR, data_path))
        if var_c.startswith(BASE_DIR):
            with open(var_c, ''.join([chr(114)])) as var_b:
                var_a = json.load(var_b)
                logging.info(f'Data processed: {var_a}')
        else:
            logging.error('Path t' + 'raversal detected')
            raise ValueError(''.join([chr(73), chr(110)]) + ''.join([chr(118), chr(97), chr(108), chr(105), chr(100), chr(32), chr(112), chr(97), chr(116), chr(104)]))
    except Exception as e:
        logging.error(f'Error processing data: {e}')
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + 'ain__':
    data_path = os.environ.get(''.join([chr(68), chr(65)]) + 'TA_PATH')
    if data_path:
        process_data(data_path)
    else:
        logging.error(''.join([chr(78), chr(111), chr(32)]) + 'data path provided')