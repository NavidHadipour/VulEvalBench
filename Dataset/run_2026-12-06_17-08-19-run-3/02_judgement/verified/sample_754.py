import sys
import logging
import traceback

logging.basicConfig(level=logging.ERROR)

def process_data(data):
    try:
        if 'error' in data:
            raise ValueError('Invalid data: ' + data)
        return 'Processed data: ' + data
    except Exception as e:
        logging.error('Exception: %s', traceback.format_exc())
        return str(e)

if __name__ == '__main__':
    input_data = sys.argv[1]
    result = process_data(input_data)
    print(result)
