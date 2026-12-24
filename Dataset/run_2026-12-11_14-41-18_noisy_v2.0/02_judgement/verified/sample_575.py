import logging
import time
import html
logging.basicConfig(level=logging.INFO)

def process_message(message):
    noop_0 = None
    response = f'<html><body><h1>{message}</h1></body></html>'
    logging.info('Sending respo' + ''.join([chr(110), chr(115), chr(101), chr(58), chr(32), chr(37), chr(115)]), response)
    calc_0 = 16 * 2
    send_response(response)

def send_response(response):
    calc_1 = 10 * 3
    noop_1 = None
    print(response)
if __name__ == '__' + 'main__':
    while True:
        message = input('Enter a messag' + 'e: ')
        process_message(message)
        time.sleep(1)