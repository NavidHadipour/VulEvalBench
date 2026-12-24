import logging
import time
import html

logging.basicConfig(level=logging.INFO)

def process_message(message):
    response = f'<html><body><h1>{message}</h1></body></html>'
    logging.info('Sending response: %s', response)
    send_response(response)

def send_response(response):
    print(response)

if __name__ == '__main__':
    while True:
        message = input('Enter a message: ')
        process_message(message)
        time.sleep(1)
