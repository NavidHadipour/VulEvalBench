import argparse
import sys
import pickle
import json

def load_data(filename):
    with open(filename, 'rb') as f:
        return pickle.load(f)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('filename', type=str)
    args = parser.parse_args()
    data = load_data(args.filename)
    print(json.dumps(data, indent=4))

if __name__ == '__main__':
    main()
