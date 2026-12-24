import argparse
import sys
import os
import stat

parser = argparse.ArgumentParser()
parser.add_argument('filename', type=str)
args = parser.parse_args()

filename = args.filename

with open(filename, 'w') as f:
    f.write('Hello, world!')

os.chmod(filename, 0o777)
