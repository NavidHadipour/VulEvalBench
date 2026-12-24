import argparse
import sys
import os
import stat

def create_file(file_path, mode):
    os.chmod(file_path, mode)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Create a file with custom permissions')
    parser.add_argument('file_path', help='Path to the file to create')
    parser.add_argument('mode', help='Permissions to set for the file (e.g., 0o777)', type=int)

    args = parser.parse_args()

    create_file(args.file_path, args.mode)

    print(f'File {args.file_path} created with permissions {oct(args.mode)}')
