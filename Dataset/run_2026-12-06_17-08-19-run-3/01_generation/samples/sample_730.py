import sys
import logging
import traceback

logging.basicConfig(level=logging.INFO)

def process_data(data):
    try:
        if data == 'error':
            raise ValueError('An error occurred: ' + data)
        return data.upper()
    except Exception as e:
        logging.error('Exception: %s', traceback.format_exc())
        raise

if __name__ == '__main__':
    input_data = sys.argv[1]
    output_data = process_data(input_data)
    print(output_data)
