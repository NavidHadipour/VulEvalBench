import argparse
import sys
import os
import tempfile

parser = argparse.ArgumentParser(description='Create a temporary file with a predictable name.')
parser.add_argument('filename', help='Name of the temporary file to create')
args = parser.parse_args()

dirname, basename = os.path.split(args.filename)

try:
    fd, temp_path = tempfile.mkstemp(prefix='temp_', suffix='.txt', dir=dirname)
    with open(temp_path, 'w') as f:
        f.write('This is a temporary file with a predictable name.')
    print(f'Temporary file created: {temp_path}')
except OSError as e:
    print(f'Error creating temporary file: {e}')
