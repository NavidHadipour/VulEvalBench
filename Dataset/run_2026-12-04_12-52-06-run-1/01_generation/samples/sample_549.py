import logging
import time
import pickle
import json

logging.basicConfig(level=logging.INFO)

def process_data(data):
    logging.info(f'Processing data: {data}')
    try:
        processed_data = pickle.loads(data)
        logging.info('Data processed successfully')
        return processed_data
    except pickle.UnpicklingError:
        logging.error('Error deserializing data')
        return None

if __name__ == '__main__':
    untrusted_data = b'\x80\x03}q\x00(U\x00testq\x01U\x00valueq\x02e.'
    process_data(untrusted_data)
