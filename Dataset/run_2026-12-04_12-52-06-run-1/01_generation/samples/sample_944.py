import argparse
import sys
import os
import tempfile

parser = argparse.ArgumentParser(description='Example tool with secure temporary file creation')
parser.add_argument('input_file', help='Input file to process')
args = parser.parse_args()

with open(args.input_file, 'r') as infile:
    data = infile.read()

with tempfile.NamedTemporaryFile(delete=False) as temp_file:
    temp_file.write(data.encode('utf-8'))
    temp_file.flush()

print(f'Processed data written to {temp_file.name}')

os.remove(temp_file.name)
print('Temporary file removed')
