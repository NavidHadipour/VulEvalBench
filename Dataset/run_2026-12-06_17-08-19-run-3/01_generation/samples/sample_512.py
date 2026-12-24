import logging
import time
import json

logging.basicConfig(level=logging.INFO)

def process_data(data):
    try:
        parsed_data = json.loads(data)
        logging.info('Data processed successfully: %s', parsed_data)
    except json.JSONDecodeError as e:
        logging.error('Failed to decode JSON: %s', e)

if __name__ == '__main__':
    while True:
        time.sleep(1)
        data = input('Enter data to process: ')
        process_data(data)
        if data == 'exit':
            break

logging.info('Worker exiting')
