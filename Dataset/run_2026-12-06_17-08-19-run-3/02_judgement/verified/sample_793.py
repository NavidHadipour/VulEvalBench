import argparse
import sys
import pickle
import json

def load_data(filename):
    with open(filename, 'rb') as f:
        data = pickle.load(f)
        return data

def process_data(data):
    return data['key']

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('filename', type=str)
    args = parser.parse_args()
    data = load_data(args.filename)
    result = process_data(data)
    print(result)

if __name__ == '__main__':
    main()
