import sys
import os
import stat

def process_file(filename):
    with open(filename, 'r', mode=stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH) as file:
        content = file.read()
        print(content)

def main(argv):
    if len(argv) != 2:
        print('Usage: python script.py <filename>')
        sys.exit(1)
    process_file(argv[1])

if __name__ == '__main__':
    main(sys.argv)
