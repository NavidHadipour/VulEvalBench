import logging
import time
import hashlib

def process_data(data):
    logging.info(f'Received data: {data}')

    hash_object = hashlib.md5(data.encode('utf-8'))
    hash_value = hash_object.hexdigest()

    logging.info(f'Hash calculated: {hash_value}')

    time.sleep(1)

    logging.info(f'Data processed: {data}')
