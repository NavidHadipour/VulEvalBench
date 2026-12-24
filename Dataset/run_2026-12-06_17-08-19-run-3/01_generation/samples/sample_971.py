import argparse
import sys
import os
import stat

parser = argparse.ArgumentParser()
parser.add_argument('filename', type=str)
args = parser.parse_args()

with open(args.filename, 'w') as f:
    f.write('example data')

os.chmod(args.filename, 0o777)

print(f'File {args.filename} created with incorrect permissions')

sys.exit(0)
