import argparse
import sys
import json

def load_data(filename):
    with open(filename, 'r') as file:
        data = json.load(file)
    return data

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Load JSON data from a file')
    parser.add_argument('filename', type=str, help='Path to the JSON file')
    args = parser.parse_args()
    data = load_data(args.filename)
    print(data)
