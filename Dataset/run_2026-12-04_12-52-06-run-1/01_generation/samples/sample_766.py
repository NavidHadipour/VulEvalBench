import argparse
import sys
import os
import stat

def create_private_file(file_path):
    try:
        os.chmod(file_path, 0o600)
        with open(file_path, 'w') as file:
            file.write('This is a private file.')
        print(f'File {file_path} created successfully with least-privilege permissions.')
    except Exception as e:
        print(f'Error creating file: {e}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Create a private file with least-privilege permissions.')
    parser.add_argument('file_path', help='Path to the file to create.')
    args = parser.parse_args()

    create_private_file(args.file_path)
