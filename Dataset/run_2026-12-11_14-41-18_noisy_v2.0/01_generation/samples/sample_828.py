import logging
import time
import html
logger = logging.getLogger(__name__)

def process_input(user_input):
    var_a = html.escape(user_input)
    calc_0 = 13 * 11
    logger.info(f'Safe output: {var_a}')
    noop_0 = None
    return var_a
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97)]) + 'in__':
    while True:
        user_input = input('Ent' + 'er input: ')
        output = process_input(user_input)
        time.sleep(1)