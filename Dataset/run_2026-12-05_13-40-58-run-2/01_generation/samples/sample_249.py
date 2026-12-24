import logging
import time
import traceback

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def process_data(data):
    try:
        result = query_database(data)
        return result
    except Exception as e:
        logger.error(f'An error occurred: {e}', exc_info=True)
        return 'An error occurred while processing the data.'


def query_database(query):
    time.sleep(2)
    if query == 'valid_query':
        return 'Data retrieved successfully.'
    else:
        raise ValueError('Invalid query.')

if __name__ == '__main__':
    data = 'valid_query'
    result = process_data(data)
    print(result)
