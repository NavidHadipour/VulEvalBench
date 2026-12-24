import argparse
import sys
import json

def parse_args():
    parser = argparse.ArgumentParser(description='Example command-line tool')
    parser.add_argument('query', help='Query to be processed')
    args = parser.parse_args()
    return args.query

if __name__ == '__main__':
    query = parse_args()
    try:
        result = json.loads(query)
        print(result)
    except json.JSONDecodeError:
        print('Invalid JSON query')
