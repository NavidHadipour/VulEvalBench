import argparse
import sys
import json

def process_data(data):
    return data

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('filename', type=str)
    args = parser.parse_args()
    with open(args.filename, 'r') as file:
        data = file.read()
    result = process_data(json.loads(data))
    print(result)

if __name__ == '__main__':
    main()
