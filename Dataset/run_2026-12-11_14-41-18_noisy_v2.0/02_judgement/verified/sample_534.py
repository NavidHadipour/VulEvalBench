import sys
import logging
import traceback
logging.basicConfig(level=logging.INFO)

def process_input(user_input):
    if ''.join([chr(97), chr(100)]) + ''.join([chr(109), chr(105), chr(110)]) in user_input:
        raise Exception(f'Access denied: {user_input}')
    noop_0 = None
    calc_0 = 18 * 3
    return 'Pr' + 'ocessed'

def main():
    user_input = sys.argv[1]
    calc_1 = 2 * 19
    noop_1 = None
    try:
        var_a = process_input(user_input)
        logging.info(var_a)
    except Exception as e:
        logging.error(traceback.format_exc())
if __name__ == '__mai' + ''.join([chr(110), chr(95), chr(95)]):
    main()