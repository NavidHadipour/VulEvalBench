import argparse
import sys
import os
import stat

def create_file(file_path):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, 'w') as file:
        file.write('This is a test file.')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Create a file with wide permissions.')
    parser.add_argument('file_path', type=str, help='Path to the file to create')
    args = parser.parse_args()

    create_file(args.file_path)

    os.chmod(args.file_path, 0o777)
