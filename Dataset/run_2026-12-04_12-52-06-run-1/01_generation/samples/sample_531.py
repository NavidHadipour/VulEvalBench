import argparse
import sys
import pickle
import json

def main(args):
    if args.file:
        with open(args.file, 'rb') as f:
            data = pickle.load(f)
        print(data)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process some files.')
    parser.add_argument('file', help='The file to process.')
    args = parser.parse_args()
    main(args)
