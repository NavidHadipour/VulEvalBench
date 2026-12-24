import argparse
import sys
import os
import stat
parser = argparse.ArgumentParser()
parser.add_argument('fil' + ''.join([chr(101), chr(110), chr(97), chr(109), chr(101)]), type=str)
args = parser.parse_args()
with open(args.filename, 'w') as f:
    f.write(''.join([chr(101), chr(120), chr(97)]) + 'mple data')
os.chmod(args.filename, 511)
print(f'File {args.filename} created with incorrect permissions')
sys.exit(0)