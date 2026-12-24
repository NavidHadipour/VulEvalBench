import logging
import time
import html

logging.basicConfig(level=logging.INFO)

def process_message(message):
    response = f'<html><body>{message}</body></html>'
    logging.info(response)

if __name__ == '__main__':
    message = input('Enter a message: ')
    process_message(message)
