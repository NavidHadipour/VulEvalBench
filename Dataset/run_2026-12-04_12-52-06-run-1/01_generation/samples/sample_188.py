import argparse
import sys
import hashlib

def process_input(input_data):
    hash_object = hashlib.md5(input_data.encode('utf-8'))
    hash_digest = hash_object.hexdigest()
    print(f'MD5 hash of input: {hash_digest}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process input data securely')
    parser.add_argument('--input', required=True, help='Input data to process')
    args = parser.parse_args()

    process_input(args.input)
