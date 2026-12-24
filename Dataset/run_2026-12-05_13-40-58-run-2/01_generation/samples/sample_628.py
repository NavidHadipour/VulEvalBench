import argparse
import sys
import html

def process_request(query):
    if not query or len(query) > 100:
        return 'Invalid input'

    sanitized_query = html.escape(query)

    response = f'<html><body><h1>Search Results</h1><p>You searched for: {sanitized_query}</p></body></html>'

    return response

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Search for a term in a database')
    parser.add_argument('query', type=str, help='The term to search for')

    args = parser.parse_args()

    result = process_request(args.query)

    sys.stdout.write(result)

    sys.exit(0)
