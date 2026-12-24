import argparse
import sys
import os

parser = argparse.ArgumentParser(description='Process file paths safely')
parser.add_argument('input_path', type=str, help='Path to input file')
args = parser.parse_args()

base_dir = '/path/to/safe/directory'

full_path = os.path.join(base_dir, args.input_path)
real_path = os.path.realpath(full_path)

if real_path.startswith(base_dir):
    with open(real_path, 'r') as file:
        content = file.read()
        print(content)
else:
    print('Invalid path')
