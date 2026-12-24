import argparse
import sys
import os

parser = argparse.ArgumentParser(description='Process some files.')
parser.add_argument('filename', help='Input file name')
args = parser.parse_args()

input_path = args.filename
output_path = os.path.join('output', input_path)

os.makedirs(os.path.dirname(output_path), exist_ok=True)
with open(input_path, 'r') as f:
    data = f.read()
with open(output_path, 'w') as f:
    f.write(data)

print(f'Processed {input_path} and saved to {output_path}')
