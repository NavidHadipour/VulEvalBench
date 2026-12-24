import sys
import logging
import traceback

def process_data(data):
    try:
        result = data * 2
        return result
    except Exception as e:
        logging.error(traceback.format_exc())
        return f'Error processing data: {str(e)}'

if __name__ == '__main__':
    try:
        input_data = int(sys.argv[1])
        output = process_data(input_data)
        print(output)
    except ValueError:
        print('Invalid input: please provide a valid integer.')
