import argparse
import sys
import os
import stat

def create_file(filename):
    file_mode = stat.S_IRUSR | stat.S_IWUSR
    with open(filename, 'w') as f:
        f.write('This is a private file.')
    os.chmod(filename, file_mode)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Create a private file')
    parser.add_argument('filename', help='The name of the file to create')
    args = parser.parse_args()

    create_file(args.filename)
