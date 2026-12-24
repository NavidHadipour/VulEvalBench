import sys
import logging
import traceback
def process_data(data):
    try:
        result = int(data)
    except ValueError as e:
        logging.error(traceback.format_exc())
        return f'Error: {str(e)}'
    return result
if __name__ == '__main__':
    data = sys.argv[1]
    print(process_data(data))
