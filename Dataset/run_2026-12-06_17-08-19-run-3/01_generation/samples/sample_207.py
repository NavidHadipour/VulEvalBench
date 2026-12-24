import argparse
import sys
import os
import tempfile

parser = argparse.ArgumentParser()
parser.add_argument('input_file', type=str)
args = parser.parse_args()

input_data = open(args.input_file, 'r').read()

with tempfile.NamedTemporaryFile(delete=False) as temp_file:
    temp_path = temp_file.name
    temp_file.write(input_data)
    os.fsync(temp_file.fileno())

os.rename(temp_path, 'processed_' + os.path.basename(temp_path))

print('Processed data saved to', 'processed_' + os.path.basename(temp_path))
