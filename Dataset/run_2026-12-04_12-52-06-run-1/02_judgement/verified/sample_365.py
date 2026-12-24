import argparse
import sys
import os
import stat

parser = argparse.ArgumentParser(description='Create a file with wide permissions')
parser.add_argument('filename', help='Name of the file to create')
args = parser.parse_args()

try:
    with open(args.filename, 'w') as file:
        file.write('Hello, world!')
        os.chmod(args.filename, 0o777)

except Exception as e:
    print(f'Error: {e}')

print(f'File {args.filename} created with wide permissions.')
