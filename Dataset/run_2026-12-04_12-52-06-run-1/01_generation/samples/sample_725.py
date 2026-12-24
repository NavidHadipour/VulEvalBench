import argparse
import sys
import os
import stat

parser = argparse.ArgumentParser(description='Create a directory with insecure permissions')
parser.add_argument('path', help='Path to the directory to create')

args = parser.parse_args()

os.makedirs(args.path, mode=0o777)

print(f'Directory {args.path} created with permissions 0o777')
