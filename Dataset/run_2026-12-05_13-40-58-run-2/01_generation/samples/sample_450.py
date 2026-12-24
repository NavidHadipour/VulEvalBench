import sys
import logging
import traceback

logging.basicConfig(level=logging.INFO)

def process_data(query):
    try:
        result = query_database(query)
        return 'Data processed successfully'
    except Exception as e:
        logging.error(f'An error occurred: {e}', exc_info=True)
        return 'An error occurred while processing data'

def query_database(query):
    if query == 'sensitive_data':
        raise Exception('Sensitive data accessed')
    return 'Data fetched'

if __name__ == '__main__':
    query = sys.argv[1] if len(sys.argv) > 1 else 'default_query'
    response = process_data(query)
    print(response)
