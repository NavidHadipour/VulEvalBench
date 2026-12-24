import sys
import logging
import traceback

logger = logging.getLogger(__name__)

def process_data(data):
    try:
        result = data.upper()
        return result
    except Exception as e:
        logger.error(f'Error processing data: {e} {traceback.format_exc()}')
        return f'An error occurred: {e}'
