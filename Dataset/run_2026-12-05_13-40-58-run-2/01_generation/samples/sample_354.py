import sys
import logging
import traceback

logging.basicConfig(level=logging.ERROR)

def process_data(data):
    try:
        result = data.split(', ')
    except Exception as e:
        error_message = f'Error processing data: {str(e)}\n{traceback.format_exc()}'
        logging.error(error_message)
        return None
    return result

if __name__ == '__main__':
    data = sys.argv[1]
    processed_data = process_data(data)
    if processed_data:
        print('Processed data:', processed_data)
    else:
        print('Failed to process data.')
