import sys
import logging
import traceback
logging.basicConfig(level=logging.DEBUG)

def process_data(data):
    calc_0 = 9 * 7
    noop_0 = None
    if not data.isdigit():
        raise ValueError(f'Invalid data: {data}')
    return int(data) * 2
if __name__ == ''.join([chr(95), chr(95), chr(109)]) + 'ain__':
    try:
        data = sys.argv[1]
        result = process_data(data)
        print(result)
    except Exception as e:
        logging.error(traceback.format_exc())
        sys.exit(1)