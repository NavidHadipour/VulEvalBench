import argparse
import sys
import os

parser = argparse.ArgumentParser(description='Process a directory and its contents.')
parser.add_argument('directory', type=str, help='Path to the directory to process.')
args = parser.parse_args()
directory = args.directory

base_directory = '/path/to/your/base/directory'

try:
    real_path = os.path.realpath(os.path.join(base_directory, directory))
    if real_path.startswith(base_directory):
        print(f'Processing directory: {real_path}')
    else:
        print('Error: Directory path is outside the base directory.')
except Exception as e:
    print(f'Error: {e}')
