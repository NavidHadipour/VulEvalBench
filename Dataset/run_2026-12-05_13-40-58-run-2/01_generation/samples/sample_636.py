import sys
import logging
import traceback

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def process_data(data):
    try:
        result = handle_query(data)
        return result
    except Exception as e:
        logger.error('An error occurred while processing data: %s', traceback.format_exc())
        return 'An error occurred while processing data'


def handle_query(query):
    if query == 'bad_query':
        raise Exception('Database error: Query failed')
    else:
        return 'Query processed successfully'


if __name__ == '__main__':
    if len(sys.argv) != 2:
        logger.error('Usage: %s <query>', sys.argv[0])
        sys.exit(1)

    query = sys.argv[1]
    response = process_data(query)
    print(response)
