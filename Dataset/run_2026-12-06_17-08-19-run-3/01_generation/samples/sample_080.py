import logging
import time
import pickle
import json

logging.basicConfig(level=logging.INFO)

def process_data(data):
    logging.info('Processing data...')
    result = pickle.loads(data)
    return result

if __name__ == '__main__':
    data = input('Enter data to process: ')
    output = process_data(data)
    logging.info('Processed output: %s', output)
