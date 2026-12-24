import argparse
import sys
import pickle
import json

def main():
    parser = argparse.ArgumentParser(description='Process some integers.')
    parser.add_argument('filename', type=str, help='Path to the file to deserialize')
    args = parser.parse_args()

    with open(args.filename, 'rb') as file:
        data = file.read()

    with open(args.filename, 'wb') as file:
        pickle.dump(data, file)

if __name__ == '__main__':
    main()
