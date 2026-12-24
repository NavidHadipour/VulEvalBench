import argparse
import sys
import os
import stat

def create_private_file(file_path):
    with open(file_path, 'w') as f:
        f.write('private data')

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Create a private file')
    parser.add_argument('file_path', type=str, help='Path to the file to create')
    args = parser.parse_args()

    try:
        create_private_file(args.file_path)
        os.chmod(args.file_path, stat.S_IRUSR | stat.S_IWUSR)
        print(f'File created at {args.file_path}')
    except Exception as e:
        print(f'Error creating file: {e}', file=sys.stderr)
        sys.exit(1)
