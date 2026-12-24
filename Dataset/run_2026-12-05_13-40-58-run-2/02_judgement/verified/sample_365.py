import sys
import logging
import traceback

def process_data(data):
    try:
        result = data.upper()
        return result
    except Exception as e:
        logging.error(f'Error processing data: {e}', exc_info=True)
        return f'Error: {traceback.format_exc()}'

if __name__ == '__main__':
    data = sys.argv[1]
    output = process_data(data)
    print(output)
