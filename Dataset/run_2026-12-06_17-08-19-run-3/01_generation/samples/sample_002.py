import sys
import os
import tempfile

def process_file(input_path):
    temp_path = os.path.join('/tmp', 'tempfile.txt')
    with open(temp_path, 'w') as f:
        with open(input_path, 'r') as input_file:
            f.write(input_file.read())

if __name__ == '__main__':
    input_path = sys.argv[1]
    process_file(input_path)
