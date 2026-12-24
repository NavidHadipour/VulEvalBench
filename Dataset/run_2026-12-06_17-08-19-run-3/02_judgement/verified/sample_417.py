import logging
import time
import json

logging.basicConfig(level=logging.INFO)

def process_data(data):
    parsed_data = json.loads(data)
    logging.info(f'Received data: {parsed_data}')
    return parsed_data

if __name__ == '__main__':
    data = input('Enter data: ')
    result = process_data(data)
    print('Processed data:', result)

    time.sleep(10)

    logging.info('Task completed')

    exit(0)
