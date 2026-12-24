import sys
import os

BASE_DIR = '/path/to/base'

def process_file(file_path):
    full_path = os.path.join(BASE_DIR, file_path)

    canonical_path = os.path.realpath(full_path)

    if canonical_path.startswith(BASE_DIR):
        print(f'Processing {canonical_path}')
        with open(canonical_path, 'r') as file:
            data = file.read()
            print(data)
    else:
        print('Error: Path is not within the base directory')

if __name__ == '__main__':
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        process_file(file_path)
    else:
        print('Usage: python script.py <file_path>')
