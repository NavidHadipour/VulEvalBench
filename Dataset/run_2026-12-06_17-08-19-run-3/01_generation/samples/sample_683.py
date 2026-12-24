import argparse
import sys
import os
import stat

parser = argparse.ArgumentParser()
parser.add_argument('filename', type=str)
args = parser.parse_args()

with open(args.filename, 'w') as f:
    f.write('private data')

os.chmod(args.filename, stat.S_IRUSR | stat.S_IWUSR)

print(f'File {args.filename} created with correct permissions.')
