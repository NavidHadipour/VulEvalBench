import argparse
import sys
import logging
import traceback

logging.basicConfig(level=logging.ERROR)

def process_query(query):
    try:
        result = query.split()
        return f'Success: {result[0]} processed successfully.'
    except Exception as e:
        logging.error(f'Error processing query: {e}', exc_info=True)
        return 'Error: An unexpected issue occurred.'

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process a query from the command line.')
    parser.add_argument('query', type=str, help='The query to process.')
    args = parser.parse_args()

    response = process_query(args.query)
    print(response)
