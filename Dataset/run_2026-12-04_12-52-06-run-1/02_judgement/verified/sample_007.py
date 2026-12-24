import argparse
import sys
import os
import tempfile

def process_file(filename):
    with open(filename, 'w') as f:
        f.write('Hello, world!')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process a file.')
    parser.add_argument('filename', help='The name of the file to process.')
    args = parser.parse_args()

    process_file(args.filename)
