import sys
import os

def process_file(base_dir, input_file):
    input_path = os.path.join(base_dir, input_file)
    
    resolved_path = os.path.realpath(input_path)
    
    if not resolved_path.startswith(base_dir):
        raise ValueError('Path traversal detected: input file path is outside the base directory')
    
    with open(resolved_path, 'r') as file:
        content = file.read()
    
    print(content)

if __name__ == '__main__':
    base_directory = '/data/processed'
    file_name = 'input.txt'
    try:
        process_file(base_directory, file_name)
    except ValueError as e:
        print(e)
