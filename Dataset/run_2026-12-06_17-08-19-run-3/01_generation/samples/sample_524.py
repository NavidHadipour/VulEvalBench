import argparse
import os
import sys

base_dir = '/safe/directory'

def get_file_path(filename):
    joined_path = os.path.join(base_dir, filename)
    real_path = os.path.realpath(joined_path)
    if not real_path.startswith(base_dir):
        raise ValueError('Invalid path traversal attempt')
    return real_path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('filename', type=str)
    args = parser.parse_args()
    try:
        file_path = get_file_path(args.filename)
        with open(file_path, 'r') as f:
            content = f.read()
            print(content)
    except Exception as e:
        print(f'Error: {e}', file=sys.stderr)

if __name__ == '__main__':
    main()
