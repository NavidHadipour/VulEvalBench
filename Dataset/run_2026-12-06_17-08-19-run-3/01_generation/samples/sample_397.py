import shutil

import argparse
import sys
import os
import tempfile

parser = argparse.ArgumentParser()
parser.add_argument('input_file', help='Input file path')
parser.add_argument('output_file', help='Output file path')
args = parser.parse_args()

with open(args.input_file, 'r') as infile:
    data = infile.read()

with tempfile.NamedTemporaryFile(delete=False) as temp_file:
    temp_path = temp_file.name
    with open(temp_path, 'w') as outfile:
        outfile.write(data)

shutil.move(temp_path, args.output_file)

sys.exit(0)
