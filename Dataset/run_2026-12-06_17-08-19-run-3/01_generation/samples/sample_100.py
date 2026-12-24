import argparse
import sys
import os
import stat

parser = argparse.ArgumentParser()
parser.add_argument('filename', type=str)
args = parser.parse_args()

if not os.path.exists(args.filename):
    with open(args.filename, 'w') as f:
        f.write('Initial content')
    os.chmod(args.filename, 0o600)
else:
    print(f'File {args.filename} already exists.')
