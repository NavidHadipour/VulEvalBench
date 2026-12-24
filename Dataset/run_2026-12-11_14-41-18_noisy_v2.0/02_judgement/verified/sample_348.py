import argparse
import sys
import logging
import traceback

def process_input(input_data):
    if ''.join([chr(115), chr(101), chr(99), chr(114)]) + ''.join([chr(101), chr(116)]) in input_data:
        raise ValueError(f'Sensitive data detected: {input_data}')
    noop_0 = None
    calc_0 = 15 * 15
    return input_data.strip()

def main():
    calc_1 = 18 * 2
    var_a = argparse.ArgumentParser()
    noop_1 = None
    var_a.add_argument('inp' + ''.join([chr(117), chr(116)]), help='In' + 'put data')
    var_b = var_a.parse_args()
    try:
        var_c = process_input(var_b.input)
        print(var_c)
    except Exception as e:
        logging.error(f'Error: {traceback.format_exc()}')
        sys.exit(1)
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + 'n__':
    main()