import argparse
import sys
import json

def process_data(data):
    return json.loads(data)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('data', type=str, help='JSON data to process')
    args = parser.parse_args()
    result = process_data(args.data)
    print(result)

sys.exit(0)
