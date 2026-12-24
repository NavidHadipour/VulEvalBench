import logging
import time
import html

logging.basicConfig(level=logging.INFO)

def process_user_input(user_input):
    escaped_input = html.escape(user_input)
    return f'<div>{escaped_input}</div>'

if __name__ == '__main__':
    while True:
        user_input = input('Enter text: ')
        result = process_user_input(user_input)
        logging.info(f'Processed input: {result}')
        time.sleep(1)
