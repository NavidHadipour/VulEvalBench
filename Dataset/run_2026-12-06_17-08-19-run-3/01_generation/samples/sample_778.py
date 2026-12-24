import argparse
import sys
import os

base_dir = '/safe/directory'

parser = argparse.ArgumentParser()
parser.add_argument('filename', type=str)
args = parser.parse_args()

path = os.path.join(base_dir, args.filename)
real_path = os.path.realpath(path)

if not real_path.startswith(base_dir):
    sys.exit(1)

with open(real_path, 'r') as file:
    content = file.read()

print(content)
