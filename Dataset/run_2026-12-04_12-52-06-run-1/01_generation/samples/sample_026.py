import logging
import time
import hashlib

logging.basicConfig(level=logging.INFO)

def process_message(message):
    logging.info(f'Received message: {message}')
    md5_hash = hashlib.md5(message.encode()).hexdigest()
    logging.info(f'MD5 Hash: {md5_hash}')

if __name__ == '__main__':
    while True:
        message = input('Enter a message to process: ')
        process_message(message)
        time.sleep(1)
