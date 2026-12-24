import logging
import time
import traceback

logger = logging.getLogger(__name__)

def process_request(request_data):
    try:
        result = query_database(request_data)
        return result
    except Exception as e:
        logger.error(f'An error occurred: {traceback.format_exc()}')
        return 'An error occurred, please try again later.'


def query_database(query_params):
    time.sleep(1)
    return 'Database query executed successfully.'
