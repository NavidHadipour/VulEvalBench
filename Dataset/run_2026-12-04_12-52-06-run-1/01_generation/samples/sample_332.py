import argparse
import sys
import os
import stat

parser = argparse.ArgumentParser(description='Create a file with least-privilege permissions')
parser.add_argument('filename', type=str, help='Name of the file to create')
args = parser.parse_args()

os.chmod(args.filename, stat.S_IRUSR | stat.S_IWUSR)

print(f'File {args.filename} created with least-privilege permissions.')
