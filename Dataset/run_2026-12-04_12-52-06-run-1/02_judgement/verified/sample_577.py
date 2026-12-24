import argparse
import sys
import hashlib

def process_data(data):
    hash_object = hashlib.md5(data.encode('utf-8'))
    hex_dig = hash_object.hexdigest()
    print(hex_dig)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process input data and print its MD5 hash.')
    parser.add_argument('data', type=str, help='The data to process.')
    args = parser.parse_args()

    process_data(args.data)
