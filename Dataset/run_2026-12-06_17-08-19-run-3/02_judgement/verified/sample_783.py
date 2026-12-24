import argparse
import sys
import os
import stat

def create_file(filename):
    with open(filename, 'w') as f:
        f.write('Hello, world!')

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('filename', type=str)
    args = parser.parse_args()
    create_file(args.filename)
    os.chmod(args.filename, 0o777)

if __name__ == '__main__':
    main()
