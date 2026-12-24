import logging
import time
import traceback

LOG = logging.getLogger(__name__)

def process_data(data):
    try:
        result = complex_query(data)
        LOG.info(f'Processed data: {result}')
        return result
    except Exception as e:
        LOG.error(f'An error occurred: {e}', exc_info=True)
        return 'An error occurred. Please contact support for assistance.'


def complex_query(query):
    time.sleep(1)
    return f'Query result for: {query}'

if __name__ == '__main__':
    try:
        data = 'example_data'
        result = process_data(data)
        print(result)
    except Exception as e:
        print(e)

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
