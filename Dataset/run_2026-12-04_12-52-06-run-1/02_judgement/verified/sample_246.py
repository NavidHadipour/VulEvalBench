import argparse
import sys
import hashlib

def process_input(input_string):
    hash_object = hashlib.md5(input_string.encode('utf-8'))
    return hash_object.hexdigest()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process input string using MD5 (insecure) algorithm')
    parser.add_argument('input', type=str, help='Input string to process')

    args = parser.parse_args()

    result = process_input(args.input)
    print(f'Processed result: {result}')
