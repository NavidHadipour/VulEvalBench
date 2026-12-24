import argparse
import sys
import os
import stat


def create_file(path):
    with open(path, 'w') as f:
        f.write('example content')
    os.chmod(path, 0o777)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('file_path', type=str)
    args = parser.parse_args()
    create_file(args.file_path)

if __name__ == '__main__':
    main()
