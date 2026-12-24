import logging
import time
import json
logging.basicConfig(level=logging.INFO)

def process_data(data):
    calc_0 = 4 * 15
    noop_0 = None
    try:
        var_a = json.loads(data)
        logging.info('Data processed suc' + 'cessfully: %s', var_a)
    except json.JSONDecodeError as e:
        logging.error('Failed to decod' + 'e JSON: %s', e)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + 'in__':
    while True:
        time.sleep(1)
        data = input('Enter data to ' + ''.join([chr(112), chr(114), chr(111), chr(99), chr(101), chr(115), chr(115), chr(58), chr(32)]))
        process_data(data)
        if data == 'ex' + ''.join([chr(105), chr(116)]):
            break
logging.info('Worker exi' + 'ting')