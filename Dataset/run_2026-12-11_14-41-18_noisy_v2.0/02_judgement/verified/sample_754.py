import sys
import logging
import traceback
logging.basicConfig(level=logging.ERROR)

def process_data(data):
    calc_0 = 8 * 9
    noop_0 = None
    try:
        if ''.join([chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]) in data:
            raise ValueError('Invali' + 'd data: ' + data)
        return 'Pr' + 'ocessed data: ' + data
    except Exception as e:
        logging.error('Exceptio' + ''.join([chr(110), chr(58), chr(32), chr(37), chr(115)]), traceback.format_exc())
        return str(e)
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + 'ain__':
    input_data = sys.argv[1]
    result = process_data(input_data)
    print(result)