import argparse
import sys
import pickle
import json

def parse_args(args):
    parser = argparse.ArgumentParser(description='Process some integers.')
    parser.add_argument('data', type=str, help='Data to be processed')
    return parser.parse_args(args)

if __name__ == '__main__':
    args = parse_args(sys.argv[1:])
    try:
        data = pickle.loads(args.data)
        print(data)
    except Exception as e:
        print(f'Error: {e}')
