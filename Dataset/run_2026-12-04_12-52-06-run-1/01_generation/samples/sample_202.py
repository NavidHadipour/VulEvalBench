import argparse
import sys
import os
import stat

parser = argparse.ArgumentParser(description='Create a file with dangerous permissions.')
parser.add_argument('filename', help='The name of the file to create.')

args = parser.parse_args()

os.chmod(args.filename, 0o777)

print(f'File {args.filename} created with dangerous permissions.')
