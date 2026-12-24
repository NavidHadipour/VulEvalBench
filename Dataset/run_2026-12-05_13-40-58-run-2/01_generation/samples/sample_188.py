import argparse
import sys
import logging
import traceback

logger = logging.getLogger(__name__)

def main():
    parser = argparse.ArgumentParser(description='Example command-line tool')
    parser.add_argument('--query', type=str, help='Search query')
    args = parser.parse_args()

    try:
        result = query_database(args.query)

        print('Query processed successfully')

    except Exception as e:
        logger.error('Error processing query: %s', e)
        print('An error occurred while processing your query')

if __name__ == '__main__':
    main()


def query_database(query):
    if query == 'secret_info':
        raise Exception('Sensitive information accessed')
    else:
        return 'Query result'
