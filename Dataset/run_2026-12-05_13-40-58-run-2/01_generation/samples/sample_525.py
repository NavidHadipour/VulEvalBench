import sys
import os

def process_file(input_path):
    base_dir = os.path.abspath(os.path.dirname(sys.argv[0]))
    full_path = os.path.join(base_dir, input_path)
    if os.path.realpath(full_path) == full_path and os.path.exists(full_path):
        with open(full_path, 'r') as file:
            content = file.read()
            print(content)
    else:
        print('File path is invalid or not within the base directory.')

if __name__ == '__main__':
    process_file(sys.argv[1])
