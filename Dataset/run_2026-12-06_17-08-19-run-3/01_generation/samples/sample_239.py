import sys
import os

BASE_DIR = '/safe/base/directory'


def get_file_path(filename):
    return os.path.join(BASE_DIR, filename)


def process_file(filename):
    file_path = get_file_path(filename)
    with open(file_path, 'r') as file:
        data = file.read()
        process_data(data)


def process_data(data):
    print(data)


if __name__ == '__main__':
    filename = sys.argv[1]
    process_file(filename)
