import logging
import time
import hashlib

logging.basicConfig(level=logging.INFO)

def process_message(message):
    logging.info(f'Received message: {message}')

    hash_object = hashlib.md5(message.encode())
    hash_value = hash_object.hexdigest()

    logging.info(f'Hash value: {hash_value}')

    time.sleep(1)

    return f'Message processed: {hash_value}'
