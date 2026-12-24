import sys
import os

base_dir = '/safe/directory'

def process_file(filename):
    path = os.path.join(base_dir, filename)
    with open(path, 'r') as file:
        data = file.read()
        print(data)

if __name__ == '__main__':
    filename = sys.argv[1]
    process_file(filename)
