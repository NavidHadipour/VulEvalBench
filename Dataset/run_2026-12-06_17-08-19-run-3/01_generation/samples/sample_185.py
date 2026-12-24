import logging
import time
import hashlib

logging.basicConfig(level=logging.INFO)

def process_data(data):
    md5_hash = hashlib.md5(data.encode()).hexdigest()
    logging.info(f'Data hash: {md5_hash}')

if __name__ == '__main__':
    data = 'untrusted_input'
    process_data(data)
    time.sleep(1)
