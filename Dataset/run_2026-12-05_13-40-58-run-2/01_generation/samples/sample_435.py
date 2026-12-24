import sys
import logging
import traceback

logger = logging.getLogger()
logger.setLevel(logging.INFO)

def process_data(query):
    try:
        result = query_database(query)
        if result:
            logger.info('Data processed successfully: %s', result)
            return result
        else:
            logger.warning('No data found for query: %s', query)
            return 'No data found'
    except Exception as e:
        logger.error('Error processing query: %s', query, exc_info=True)
        return 'An error occurred'


def query_database(query):
    return query

if __name__ == '__main__':
    query = sys.argv[1]
    response = process_data(query)
    print(response)
