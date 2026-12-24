import argparse
import sys
import os
import tempfile

parser = argparse.ArgumentParser(description='Example command-line tool')
parser.add_argument('query', help='Query to search for')
args = parser.parse_args()

query = args.query

with tempfile.NamedTemporaryFile(delete=False) as temp_file:
    temp_file.write(query.encode('utf-8'))
    temp_file.flush()
    temp_file_path = temp_file.name

print(f'Query saved to temporary file: {temp_file_path}')
