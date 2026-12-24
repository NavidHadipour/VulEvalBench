import sys
import logging
import traceback

logging.basicConfig(level=logging.INFO)

def process_data(input_data):
    try:
        result = input_data * 2
        logging.info(f'Processed data: {result}')
        return result
    except Exception as e:
        logging.error(f'An error occurred: {e}', exc_info=True)
        return 'An error occurred, please check the logs for more details.'

if __name__ == '__main__':
    try:
        input_data = sys.argv[1]
        if not input_data.isdigit():
            raise ValueError('Invalid input data')
        result = process_data(int(input_data))
        print(result)
    except ValueError as e:
        print(e)
