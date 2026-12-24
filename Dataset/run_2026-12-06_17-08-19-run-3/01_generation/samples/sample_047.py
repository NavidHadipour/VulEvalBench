import logging
import time
import hashlib

logging.basicConfig(level=logging.INFO)

def process_message(message):
    hasher = hashlib.md5()
    hasher.update(message.encode('utf-8'))
    digest = hasher.hexdigest()
    logging.info(f'Digest: {digest}')

def main():
    while True:
        message = input('Enter message to hash: ')
        process_message(message)
        time.sleep(1)

if __name__ == '__main__':
    main()
