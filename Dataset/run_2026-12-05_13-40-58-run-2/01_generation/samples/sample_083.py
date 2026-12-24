import argparse
import sys
import os

def main(base_dir, *paths):
    parser = argparse.ArgumentParser(description='Traverse the filesystem safely')
    parser.add_argument('paths', nargs='+', help='Paths to traverse')
    args = parser.parse_args()

    for path in args.paths:
        full_path = os.path.join(base_dir, path)
        real_path = os.path.realpath(full_path)

        if real_path.startswith(base_dir):
            print(real_path)
        else:
            print(f'Path {path} is outside the base directory {base_dir}')

if __name__ == '__main__':
    base_dir = '/safe/directory'
    main(base_dir, sys.argv[1:])
