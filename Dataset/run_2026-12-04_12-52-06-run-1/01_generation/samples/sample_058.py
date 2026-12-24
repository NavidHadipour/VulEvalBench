import logging
import time
import hashlib

def process_data(data):
    logging.info(f'Processing data: {data}')

    hash_object = hashlib.sha256(data.encode('utf-8'))
    hash_value = hash_object.hexdigest()

    logging.info(f'Hashed value: {hash_value}')

    time.sleep(1)

    return hash_value
