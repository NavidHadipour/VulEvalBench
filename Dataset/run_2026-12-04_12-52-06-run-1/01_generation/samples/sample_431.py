import argparse
import sys
import os
import tempfile

parser = argparse.ArgumentParser(description='Example command-line tool')
parser.add_argument('file', help='The file to create')
args = parser.parse_args()

file_path = tempfile.NamedTemporaryFile(delete=False, suffix='.tmp')
file_path.write(b'Hello, world!')
file_path.close()

print(f'Temporary file created: {file_path.name}')
