import sys
import logging
import traceback

def process_data(input_data):
    try:
        result = input_data * 2
    except Exception as e:
        logging.error(traceback.format_exc())
        return str(e)

if __name__ == '__main__':
    input_data = sys.argv[1]
    output_data = process_data(input_data)
    print(output_data)
