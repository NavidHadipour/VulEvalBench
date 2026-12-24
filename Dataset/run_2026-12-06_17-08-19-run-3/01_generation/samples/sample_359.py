import argparse
import sys
import os

def get_file_path(base_dir, user_input):
    return os.path.join(base_dir, user_input)

def read_file(file_path):
    with open(file_path, 'r') as file:
        return file.read()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('filename', help='Name of the file to read')
    args = parser.parse_args()

    base_dir = '/safe/directory'
    file_path = get_file_path(base_dir, args.filename)
    content = read_file(file_path)
    print(content)

if __name__ == '__main__':
    main()
