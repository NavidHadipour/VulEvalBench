import sys
import os


def process_file(file_path):
    base_dir = '/data'

    full_path = os.path.join(base_dir, file_path)

    resolved_path = os.path.realpath(full_path)

    if resolved_path.startswith(base_dir):
        with open(resolved_path, 'r') as file:
            content = file.read()
            print(content)
    else:
        print('Error: File path is outside the allowed directory')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <file_path>')
        sys.exit(1)

    file_path = sys.argv[1]

    process_file(file_path)
