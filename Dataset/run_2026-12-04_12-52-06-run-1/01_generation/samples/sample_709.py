import argparse
import sys
import pickle
import json

parser = argparse.ArgumentParser(description='Deserialize input to JSON and print the result.')
parser.add_argument('input', type=str, help='Path to the input file containing JSON data')

args = parser.parse_args()

try:
    with open(args.input, 'r') as f:
        data = json.load(f)

    print(json.dumps(data, indent=4))

except (json.JSONDecodeError, FileNotFoundError) as e:
    print(f'Error: {e}')
