import sys
import logging
import traceback

logging.basicConfig(level=logging.ERROR)

def process_data(data):
    try:
        result = 10 / data
    except Exception as e:
        logging.error(traceback.format_exc())
        return 'An error occurred. Please try again later.'

if __name__ == '__main__':
    input_data = float(sys.argv[1])
    response = process_data(input_data)
    print(response)
