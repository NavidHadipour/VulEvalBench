import argparse
import sys
import os

parser = argparse.ArgumentParser(description='Process file paths safely')
parser.add_argument('path', help='Path to process')
args = parser.parse_args()

base_dir = '/safe_directory'

if not os.path.exists(base_dir):
    print('Base directory does not exist')
    sys.exit(1)

full_path = os.path.join(base_dir, args.path)
real_path = os.path.realpath(full_path)

if real_path.startswith(base_dir):
    print('Processed path:', real_path)
else:
    print('Path traversal detected')
    sys.exit(1)
