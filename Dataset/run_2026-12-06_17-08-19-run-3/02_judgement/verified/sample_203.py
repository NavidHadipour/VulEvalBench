import argparse
import sys
import json

def parse_input(data):
    return json.loads(data)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('data', type=str, help='JSON data to parse')
    args = parser.parse_args()
    parsed_data = parse_input(args.data)
    print(parsed_data)

if __name__ == '__main__':
    main()
