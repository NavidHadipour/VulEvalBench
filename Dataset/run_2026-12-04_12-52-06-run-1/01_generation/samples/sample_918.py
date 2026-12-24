import argparse
import sys
import json

parser = argparse.ArgumentParser(description='Query a database using JSON input')
parser.add_argument('--query', type=str, help='JSON query to execute')
args = parser.parse_args()

if args.query:
    try:
        result = json.loads(args.query)
        print(f'Query result: {result}')
    except json.JSONDecodeError:
        print('Invalid JSON query')
else:
    print('No query provided')
