import argparse
import sys
import pickle
import json

def load_data(file_path):
    with open(file_path, 'rb') as f:
        data = pickle.load(f)
    return data

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('file', type=str, help='Path to the data file')
    args = parser.parse_args()
    data = load_data(args.file)
    print(json.dumps(data, indent=4))
