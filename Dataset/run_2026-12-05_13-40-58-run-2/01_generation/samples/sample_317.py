import sys
import logging
import traceback

def process_data(data):
    try:
        result = data.upper()
        return result
    except Exception as e:
        logging.error('An error occurred: %s', traceback.format_exc())
        return str(e)
