import argparse
import sys
import os
import stat

def create_private_file(filename):
    with open(filename, 'w') as f:
        f.write('secret data')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('filename', type=str)
    args = parser.parse_args()
    create_private_file(args.filename)
    os.chmod(args.filename, stat.S_IRUSR | stat.S_IWUSR)
