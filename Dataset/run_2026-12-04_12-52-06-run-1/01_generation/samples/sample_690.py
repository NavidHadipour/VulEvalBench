import argparse
import sys
import os
import tempfile

parser = argparse.ArgumentParser(description='Example tool with safe temporary file creation')
parser.add_argument('--output', type=str, help='Output file path')
args = parser.parse_args()

with tempfile.NamedTemporaryFile(delete=False, mode='w+b') as temp_file:
    temp_file.write(b'Some data to write')

os.unlink(temp_file.name)

print(f'Created temporary file: {temp_file.name}')

os.remove(temp_file.name)
