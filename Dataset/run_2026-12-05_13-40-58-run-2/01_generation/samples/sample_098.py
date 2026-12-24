import sys
import logging
import traceback

def process_data(data):
    try:
        result = data * 2
    except Exception as e:
        logging.error(traceback.format_exc())
        return 'Error occurred while processing data'

if __name__ == '__main__':
    example_data = '123'
    print(process_data(example_data))
