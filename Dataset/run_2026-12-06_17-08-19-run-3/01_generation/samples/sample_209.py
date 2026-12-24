import logging
import time
import traceback

logging.basicConfig(filename='error.log', level=logging.ERROR)

def process_data(data):
    try:
        result = 10 / data
        return result
    except Exception as e:
        logging.error(traceback.format_exc())
        return 'Error processing data'

if __name__ == '__main__':
    data = int(input())
    result = process_data(data)
    print(result)
