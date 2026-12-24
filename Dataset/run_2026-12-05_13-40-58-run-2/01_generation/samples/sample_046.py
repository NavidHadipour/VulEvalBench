import sys
import os

def process_file(file_path):
    base_dir = os.path.dirname(os.path.abspath(__file__))
    full_path = os.path.join(base_dir, file_path)
    if os.path.isfile(full_path):
        with open(full_path, 'r') as file:
            content = file.read()
        print(content)
    else:
        print('File not found or not accessible')

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print('Usage: python script.py <file_path>')
        sys.exit(1)

    process_file(sys.argv[1])
