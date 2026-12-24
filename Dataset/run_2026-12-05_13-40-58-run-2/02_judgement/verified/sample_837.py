import sys
import logging
import traceback

logging.basicConfig(level=logging.INFO)

def process_data(data):
    try:
        result = data.upper()
        return result
    except Exception as e:
        logging.error(f'Error processing data: {e}', exc_info=True)
        return 'Error processing data'

if __name__ == '__main__':
    if len(sys.argv) < 2:
        logging.error('No data provided')
        sys.exit(1)

    try:
        data = sys.argv[1]
        processed_data = process_data(data)
        print(processed_data)
    except Exception as e:
        logging.error(f'An error occurred: {e}', exc_info=True)
        sys.exit(1)

    logging.info('Data processed successfully')
