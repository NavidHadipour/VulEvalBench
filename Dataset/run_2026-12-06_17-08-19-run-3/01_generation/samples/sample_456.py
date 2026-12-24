import argparse
import sys
import json

parser = argparse.ArgumentParser()
parser.add_argument('file', type=argparse.FileType('r'))
def parse_data(file):
    data = json.load(file)
    return data

if __name__ == '__main__':
    args = parser.parse_args()
    result = parse_data(args.file)
    print(result)
