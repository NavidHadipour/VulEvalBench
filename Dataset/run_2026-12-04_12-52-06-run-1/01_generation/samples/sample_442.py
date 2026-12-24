import argparse
import sys
import os
import tempfile

def process_query(query):
    print(f'Processing query: {query}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Example Command-Line Tool')
    parser.add_argument('query', type=str, help='The query to process')
    args = parser.parse_args()

    with tempfile.NamedTemporaryFile(delete=False) as temp_file:
        temp_file.write(args.query.encode())
        temp_file.flush()

    process_query(args.query)

    os.remove(temp_file.name)
