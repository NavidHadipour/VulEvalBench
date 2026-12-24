import argparse
import sys
import logging
import traceback

logging.basicConfig(level=logging.ERROR, format='%(asctime)s - %(levelname)s - %(message)s')

parser = argparse.ArgumentParser(description='Example CLI Tool')
parser.add_argument('--query', help='Search query')
args = parser.parse_args()

try:
    query = args.query
    if not query:
        logging.error('No query provided')
        sys.exit(1)

    result = 'Search results for: ' + query

    def sensitive_function(query):
        logging.error('Sensitive data logged: ' + query)
        return 'Sensitive data processed'

    sensitive_function(query)

    print(result)

except Exception as e:
    logging.error('An error occurred: %s', e)
    traceback.print_exc()
    sys.exit(1)

print('Operation completed successfully')
