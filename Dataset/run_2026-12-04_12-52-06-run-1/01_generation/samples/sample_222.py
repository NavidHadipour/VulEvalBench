import argparse
import sys
import json

def parse_data(input_data):
    return json.loads(input_data)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process input data.')
    parser.add_argument('input_file', type=str, help='Path to input file containing JSON data.')
    args = parser.parse_args()

    try:
        with open(args.input_file, 'r') as file:
            data = file.read()
        parsed_data = parse_data(data)
        print(parsed_data)
    except FileNotFoundError:
        print(f'Error: File not found: {args.input_file}')
    except json.JSONDecodeError:
        print(f'Error: Invalid JSON format in file: {args.input_file}')
