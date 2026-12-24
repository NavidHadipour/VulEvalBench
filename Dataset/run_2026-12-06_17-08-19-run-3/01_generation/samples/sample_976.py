import sys
import logging
import traceback

logging.basicConfig(level=logging.INFO)

def process_input(data):
    try:
        result = int(data)
    except ValueError as e:
        logging.error(e)
        raise

if __name__ == '__main__':
    input_data = sys.argv[1]
    process_input(input_data)
