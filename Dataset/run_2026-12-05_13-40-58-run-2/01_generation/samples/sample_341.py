import sys
import logging
import traceback

logging.basicConfig(level=logging.INFO)

def process_data(data):
    try:
        result = query_sensitive_data(data)
        logging.info(f'Processed data: {result}')
        return result
    except Exception as e:
        logging.error(f'Error processing data: {e}', exc_info=True)
        return 'An error occurred while processing data'


def query_sensitive_data(query):
    return f'Sensitive data found: {query}'

if __name__ == '__main__':
    user_input = 'sensitive_data'
    processed_output = process_data(user_input)
    print(processed_output)
