import argparse
import sys
import json

def process_data(data):
    try:
        parsed_data = json.loads(data)
        print(parsed_data)
    except json.JSONDecodeError:
        print('Error: Invalid JSON data')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process JSON data')
    parser.add_argument('data', type=str, help='JSON data to process')
    args = parser.parse_args()

    process_data(args.data)
