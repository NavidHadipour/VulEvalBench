import sys
import logging
import traceback

logging.basicConfig(level=logging.INFO)

def process_data(data):
    try:
        result = query_database(data)
        return f'Processed data: {result}'
    except Exception as e:
        logging.error(f'Error processing data: {e}', exc_info=True)
        return 'An error occurred while processing data.'

def query_database(query):
    if query == 'bad_query':
        raise Exception('Sensitive information revealed in stack trace')
    return 'Data processed successfully'

if __name__ == '__main__':
    data = sys.argv[1]
    print(process_data(data))
