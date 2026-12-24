import sys
import os

def process_file(input_path):
    base_dir = '/path/to/allowed/directory'

    full_path = os.path.realpath(input_path)

    if not full_path.startswith(base_dir):
        print('Error: File path is outside the allowed directory.')
        return

    print(f'Processing file: {full_path}')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <input_file_path>')
        sys.exit(1)

    process_file(sys.argv[1])
