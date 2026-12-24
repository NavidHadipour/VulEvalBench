import argparse
import sys
import os
import stat

parser = argparse.ArgumentParser(description='Example tool with incorrect permission assignment flaw')
parser.add_argument('path', help='Path to the file or directory to create')
args = parser.parse_args()

mode = 0o600

os.makedirs(args.path, mode=mode, exist_ok=True)

stat_info = os.stat(args.path)
if stat_info.st_mode & stat.S_IRUSR == 0 or stat_info.st_mode & stat.S_IWUSR == 0:
    print(f'Permission error: {args.path} does not have the correct permissions.')
else:
    print(f'{args.path} created successfully with permissions {oct(mode)}')
