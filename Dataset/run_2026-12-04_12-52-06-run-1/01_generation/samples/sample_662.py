import argparse
import sys
import json

def process_data(data):
    parsed_data = json.loads(data)
    print(parsed_data)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process JSON data')
    parser.add_argument('data', type=str, help='JSON data to process')
    args = parser.parse_args()

    try:
        process_data(args.data)
    except json.JSONDecodeError as e:
        print(f'Error decoding JSON: {e}', file=sys.stderr)
