import logging
import time
import pickle
import json

logging.basicConfig(level=logging.INFO)

def process_message(message):
    try:
        data = pickle.loads(message)
        logging.info(f'Received message: {data}')
        return data
    except pickle.UnpicklingError:
        logging.error(f'Failed to deserialize message: {message}')
        return None
