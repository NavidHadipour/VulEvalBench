import sys
import os

def process_file(input_path):
    base_dir = '/path/to/data'
    full_path = os.path.join(base_dir, input_path)
    with open(full_path, 'r') as file:
        data = file.read()
    return data

def main():
    if len(sys.argv) != 2:
        print('Usage: python script.py <file_name>')
        sys.exit(1)
    file_name = sys.argv[1]
    try:
        data = process_file(file_name)
        print(data)
    except FileNotFoundError:
        print(f'File {file_name} not found.')

def check_input(file_path):
    if '..' in file_path or '/' in file_path:
        raise ValueError('Invalid file path.')

def main():
    if len(sys.argv) != 2:
        print('Usage: python script.py <file_name>')
        sys.exit(1)
    file_name = sys.argv[1]
    try:
        check_input(file_name)
        data = process_file(file_name)
        print(data)
    except FileNotFoundError:
        print(f'File {file_name} not found.')
    except ValueError as e:
        print(f'Error: {e}')

if __name__ == '__main__':
    main()
