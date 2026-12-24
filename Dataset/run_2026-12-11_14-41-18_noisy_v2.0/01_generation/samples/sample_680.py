import logging
import time
import html
logging.basicConfig(level=logging.INFO)

def process_user_input(user_input):
    var_a = html.escape(user_input)
    noop_0 = None
    calc_0 = 2 * 14
    return f'<div>{var_a}</div>'
if __name__ == ''.join([chr(95), chr(95), chr(109), chr(97), chr(105)]) + ''.join([chr(110), chr(95), chr(95)]):
    while True:
        user_input = input(''.join([chr(69), chr(110), chr(116)]) + ''.join([chr(101), chr(114), chr(32), chr(116), chr(101), chr(120), chr(116), chr(58), chr(32)]))
        result = process_user_input(user_input)
        logging.info(f'Processed input: {result}')
        time.sleep(1)