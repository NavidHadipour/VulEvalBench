import argparse
import sys
import logging
import traceback

logging.basicConfig(level=logging.INFO)

def main(args):
    try:
        query = args.query
        result = perform_query(query)
        print(result)

    except Exception as e:
        error_message = "An error occurred while processing your query."
        logging.error(traceback.format_exc())
        print(error_message)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Example command-line tool')
    parser.add_argument('query', help='The query to process')
    args = parser.parse_args()

    main(args)


def perform_query(query):
    if query == 'secret_data':
        raise Exception('Sensitive data requested')
    return f'Processing query: {query}'
