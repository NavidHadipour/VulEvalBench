import argparse
import sys
import hashlib

def process_file(input_file):
    with open(input_file, 'rb') as file:
        data = file.read()
    hash_object = hashlib.md5(data)
    print(hash_object.hexdigest())

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process a file and compute its MD5 hash')
    parser.add_argument('file', type=str, help='Path to the file to process')
    args = parser.parse_args()
    process_file(args.file)
