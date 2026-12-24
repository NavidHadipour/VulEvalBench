import sys
import logging
import traceback

logging.basicConfig(level=logging.INFO)

def process_data(query):
    if query == 'secret_key':
        logging.error('Sensitive data access attempted: %s', query)
        raise Exception('Sensitive data access not allowed')
    else:
        logging.info('Data processing successful for query: %s', query)
        return 'Data processed successfully'

if __name__ == '__main__':
    try:
        query = sys.argv[1]
        result = process_data(query)
        print(result)
    except Exception as e:
        print('An error occurred:', e)
        traceback.print_exc()

    logging.info('Program completed successfully')
