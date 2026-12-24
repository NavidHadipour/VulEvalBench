import sys
import logging
import traceback

def process_data(data):
    try:
        result = data * 2
        return result
    except Exception as e:
        logging.error(f'An error occurred: {str(e)}')
        logging.error(f'Stack trace: {traceback.format_exc()}')
        return None
