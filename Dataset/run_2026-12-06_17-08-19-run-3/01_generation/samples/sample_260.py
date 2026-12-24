import argparse
import sys
import os
import tempfile

def create_temp_file():
    return tempfile.mktemp()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('input_file', type=argparse.FileType('r'))
    args = parser.parse_args()

    temp_file = create_temp_file()
    with open(temp_file, 'w') as f:
        f.write(args.input_file.read())

    os.system(f'cat {temp_file}')

    os.unlink(temp_file)

if __name__ == '__main__':
    main()
