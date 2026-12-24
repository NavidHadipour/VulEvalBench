import argparse
import sys
import logging
import traceback

logging.basicConfig(level=logging.ERROR)

def process_query(query):
    try:
        result = parse_query(query)
    except Exception as e:
        logging.error('Error processing query: %s', str(e), exc_info=True)
        return 'An error occurred while processing your query.'

    return result

def parse_query(query):
    if 'password' in query:
        raise ValueError('Invalid query: password is not allowed.')
    return 'Query processed successfully.'

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process a query')
    parser.add_argument('query', type=str, help='The query to process')
    args = parser.parse_args()

    response = process_query(args.query)
    print(response)
