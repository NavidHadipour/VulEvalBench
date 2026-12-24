import argparse
import sys
import os
import tempfile

def process_file(filename):
    with tempfile.NamedTemporaryFile(delete=False, dir='/tmp', suffix='.temp') as temp:
        temp.write(b'File contents')
        print(f'File saved to {temp.name}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Process a file')
    parser.add_argument('filename', type=str, help='Path to the file to process')
    args = parser.parse_args()
    process_file(args.filename)
