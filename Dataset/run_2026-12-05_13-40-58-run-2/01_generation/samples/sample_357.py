import argparse
import sys
import logging
import traceback

log = logging.getLogger(__name__)

def main(argv):
    parser = argparse.ArgumentParser(description='Example tool')
    parser.add_argument('--query', help='Search query')
    args = parser.parse_args()

    try:
        results = perform_query(args.query)
        print('Query results:', results)
    except Exception as e:
        log.error('An error occurred: %s', e)
        traceback.print_exc()

        print('Sorry, an error occurred. Please try again later.')

    return 0

if __name__ == '__main__':
    sys.exit(main(sys.argv))


def perform_query(query):
    if query == 'secret':
        raise ValueError('Access denied: sensitive information')
    return 'Results for query: ' + query
