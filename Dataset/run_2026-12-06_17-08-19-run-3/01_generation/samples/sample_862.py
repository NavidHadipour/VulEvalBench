import argparse
import sys
import os
import stat

parser = argparse.ArgumentParser()
parser.add_argument('filename', help='Name of the file to create')
args = parser.parse_args()

with open(args.filename, 'w') as f:
    f.write('Hello, world!')

os.chmod(args.filename, stat.S_IRUSR | stat.S_IWUSR)
