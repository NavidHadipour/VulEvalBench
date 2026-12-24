import argparse
import sys
import os
import stat

parser = argparse.ArgumentParser()
parser.add_argument('file_path', help='Path to the file to create')
args = parser.parse_args()

file_path = args.file_path

os.makedirs(os.path.dirname(file_path), exist_ok=True)

with open(file_path, 'w') as f:
    os.chmod(file_path, stat.S_IRUSR | stat.S_IWUSR)

print(f'File created at {file_path} with correct permissions.')
