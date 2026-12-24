import sys
import logging
import traceback

logging.basicConfig(level=logging.ERROR)

def process_data(data):
    try:
        result = int(data) * 2
        return result
    except ValueError as e:
        logging.error(traceback.format_exc())
        return 'Invalid input, please provide a valid number.'

if __name__ == '__main__':
    input_data = sys.argv[1]
    output = process_data(input_data)
    print(output)
