import argparse
import sys
import pickle
import json

def main():
    parser = argparse.ArgumentParser(description='Example command-line tool')
    parser.add_argument('input_file', help='Path to the input file')
    args = parser.parse_args()

    with open(args.input_file, 'rb') as file:
        untrusted_data = file.read()

    try:
        deserialized_data = pickle.load(untrusted_data)
        print('Deserialized data:', deserialized_data)
    except pickle.UnpicklingError:
        print('Error deserializing data: invalid pickle format')

if __name__ == '__main__':
    main()
