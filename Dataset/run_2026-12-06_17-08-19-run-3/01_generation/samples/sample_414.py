import sys
import logging
import traceback

logging.basicConfig(level=logging.INFO)

def process_data(data):
    try:
        result = int(data) * 2
    except ValueError as e:
        logging.error(f'Error processing data: {e}')
        raise ValueError('Invalid input') from e

if __name__ == '__main__':
    data = sys.argv[1]
    process_data(data)
    print(f'Result: {data}')
