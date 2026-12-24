import sys
import os
import stat

def process_file(filename):
    file_mode = 0o600
    try:
        with open(filename, 'r', mode=file_mode) as file:
            content = file.read()
            print(content)
    except PermissionError:
        print(f'Permission denied to read {filename}.')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <filename>')
        sys.exit(1)
    process_file(sys.argv[1])
