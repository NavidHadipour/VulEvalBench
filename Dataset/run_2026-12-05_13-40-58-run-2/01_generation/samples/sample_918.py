import argparse
import sys
import os

parser = argparse.ArgumentParser(description='Process a file from a directory of your choice')
parser.add_argument('directory', type=str, help='The directory to search for files')
parser.add_argument('filename', type=str, help='The name of the file to process')

args = parser.parse_args()

base_directory = '/path/to/base/directory'

full_path = os.path.join(base_directory, args.directory, args.filename)

if os.path.realpath(full_path) == full_path and full_path.endswith(args.filename):
    print(f'Processing file: {full_path}')
else:
    print('Invalid path or file name')

sys.exit(0)
