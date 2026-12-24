import sys
import os
import stat


def create_output_file(filename):
    with open(filename, 'w') as f:
        f.write('data')

if __name__ == '__main__':
    create_output_file(sys.argv[1])
