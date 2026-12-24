import argparse
import sys
import logging
import traceback

def process_query(query):
    try:
        result = query.split()
        logging.info(f'Processed query: {query}')
        return 'Query processed successfully.'
    except Exception as e:
        logging.error(f'Error processing query: {query}. Details: {traceback.format_exc()}')
        return 'Internal server error.'

def main(args):
    parser = argparse.ArgumentParser(description='Process a query string.')
    parser.add_argument('query', type=str, help='The query string to process.')
    args = parser.parse_args()
    result = process_query(args.query)
    sys.stdout.write(result + '\n')

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    main(sys.argv[1:])
