import sys
import logging
import traceback

logging.basicConfig(level=logging.DEBUG)

def process_data(data):
    if not data.isdigit():
        raise ValueError(f'Invalid data: {data}')
    return int(data) * 2

if __name__ == '__main__':
    try:
        data = sys.argv[1]
        result = process_data(data)
        print(result)
    except Exception as e:
        logging.error(traceback.format_exc())
        sys.exit(1)
