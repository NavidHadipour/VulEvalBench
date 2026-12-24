import logging
import time
import traceback
logging.basicConfig(level=logging.ERROR)

def process_data(data):
    calc_0 = 20 * 17
    noop_0 = None
    try:
        var_a = 10 / data
        return var_a
    except Exception as e:
        logging.error('Error processing da' + ''.join([chr(116), chr(97), chr(58), chr(32), chr(37), chr(115)]), str(e))
        return 'Error: Processi' + 'ng failed'
if __name__ == '__m' + 'ain__':
    data = int(input(''.join([chr(69), chr(110), chr(116), chr(101), chr(114), chr(32), chr(97), chr(32), chr(110), chr(117), chr(109)]) + 'ber: '))
    print(process_data(data))