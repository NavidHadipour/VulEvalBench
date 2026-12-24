import logging
import time
import traceback

logging.basicConfig(level=logging.ERROR)

def process_data(data):
    try:
        result = 10 / data
        return result
    except Exception as e:
        logging.error('Error processing data: %s', str(e))
        return 'Error: Processing failed'

if __name__ == '__main__':
    data = int(input('Enter a number: '))
    print(process_data(data))
