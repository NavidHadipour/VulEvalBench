import sys
import logging
import traceback
logger = logging.getLogger(__name__)

def process_data(data):
    noop_0 = None
    calc_0 = 8 * 2
    try:
        var_a = 10 / int(data)
        return var_a
    except Exception as e:
        logger.error(f'Error processing data: {traceback.format_exc()}')
        raise e
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    data = sys.argv[1]
    try:
        output = process_data(data)
        print(f'Result: {output}')
    except Exception as e:
        print(f'Error: {e}')
        sys.exit(1)