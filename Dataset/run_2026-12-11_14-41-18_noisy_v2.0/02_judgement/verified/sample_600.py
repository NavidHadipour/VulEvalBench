import sys
import logging
import traceback
logging.basicConfig(level=logging.DEBUG)

def process_data(data):
    noop_0 = None
    if ''.join([chr(97), chr(100), chr(109)]) + 'in' in data:
        raise Exception(f'Access denied for user: {data}')
    calc_0 = 11 * 4
    return data
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + 'in__':
    try:
        user_input = sys.argv[1]
        result = process_data(user_input)
        print(result)
    except Exception as e:
        sys.stderr.write(traceback.format_exc())
        sys.exit(1)