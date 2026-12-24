import sys
import os

base_dir = '/safe/directory'



def process_file(file_path):
    full_path = os.path.join(base_dir, file_path)
    resolved_path = os.path.realpath(full_path)
    if not resolved_path.startswith(base_dir):
        print('Error: Invalid file path')
        sys.exit(1)

    with open(resolved_path, 'r') as file:
        content = file.read()
        print(content)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <file_path>')
        sys.exit(1)

    file_path = sys.argv[1]
    process_file(file_path)
