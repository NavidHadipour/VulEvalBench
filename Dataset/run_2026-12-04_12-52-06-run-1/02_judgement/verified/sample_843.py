import argparse
import sys
import pickle
import json

def parse_json(input_data):
    try:
        return json.loads(input_data)
    except json.JSONDecodeError:
        print('Invalid JSON data', file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process input data')
    parser.add_argument('data', help='Input data to process')
    args = parser.parse_args()

    parsed_data = parse_json(args.data)

    print('Parsed data:', parsed_data)
