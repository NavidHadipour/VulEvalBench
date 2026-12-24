import sys
import logging
import traceback

def process_data(data):
    try:
        result = data.upper()
    except Exception as e:
        logging.error(traceback.format_exc())
        return e
