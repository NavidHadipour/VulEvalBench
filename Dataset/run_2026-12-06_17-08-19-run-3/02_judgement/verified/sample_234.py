import logging
import time
import traceback

logging.basicConfig(level=logging.ERROR)

def process_data(data):
    try:
        if data['query'] == 'invalid':
            raise ValueError('Invalid query provided')
        return 'Data processed successfully'
    except Exception as e:
        logging.error(traceback.format_exc())
        return 'An error occurred while processing data'

if __name__ == '__main__':
    data = {'query': 'select * from users'}
    if data['query'] == 'invalid':
        data['query'] = 'select * from users'
    result = process_data(data)
    print(result)
