import logging
import time
import html

logger = logging.getLogger(__name__)

def process_input(user_input):
    safe_output = html.escape(user_input)
    logger.info(f'Safe output: {safe_output}')
    return safe_output

if __name__ == '__main__':
    while True:
        user_input = input('Enter input: ')
        output = process_input(user_input)
        time.sleep(1)
