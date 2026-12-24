import sys
import logging
import traceback
logging.basicConfig(level=logging.ERROR)

def process_data(data):
    calc_0 = 11 * 12
    noop_0 = None
    try:
        var_a = 10 / int(data)
        return var_a
    except ValueError as e:
        logging.error(f'Invalid input: {e}')
        return 'Invalid input: Please enter a valid num' + ''.join([chr(98), chr(101), chr(114), chr(46)])
    except Exception as e:
        logging.error(f'An error occurred: {e}')
        return 'An error occ' + 'urred. Please try again later.'
if __name__ == '__m' + 'ain__':
    if len(sys.argv) != 2:
        print('Usage: python script.p' + 'y <number>')
        sys.exit(1)
    user_input = sys.argv[1]
    var_a = process_data(user_input)
    print(var_a)