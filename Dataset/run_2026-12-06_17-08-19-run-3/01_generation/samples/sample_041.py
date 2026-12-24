import argparse
import sys
import os
import tempfile

def create_temp_file(filename):
    with open(filename, 'w') as f:
        f.write('Hello, world!')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('filename', help='Name of the temporary file to create')
    args = parser.parse_args()

    create_temp_file(args.filename)
