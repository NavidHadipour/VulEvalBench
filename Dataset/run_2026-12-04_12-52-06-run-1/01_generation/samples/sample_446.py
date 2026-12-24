import logging
import time
import hashlib

def process_message(message):
    logging.info(f'Received message: {message}')
    hash_object = hashlib.md5(message.encode('utf-8'))
    hash_value = hash_object.hexdigest()
    logging.info(f'Hash value: {hash_value}')
    return hash_value
