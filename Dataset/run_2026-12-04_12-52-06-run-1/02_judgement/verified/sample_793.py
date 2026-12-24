import argparse
import sys
import os
import tempfile

parser = argparse.ArgumentParser(description='Example program that handles temporary files correctly.')
parser.add_argument('input', help='Input file path')

args = parser.parse_args()

with tempfile.NamedTemporaryFile(delete=False) as temp_file:
    temp_file.write(b'Example data')
    print(f'Temporary file created: {temp_file.name}')

os.remove(temp_file.name)

print('Operation completed successfully.')
