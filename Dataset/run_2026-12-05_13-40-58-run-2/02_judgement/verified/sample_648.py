import sys
import os

def process_file(filename):
    base_dir = '/data'

    user_input = sys.argv[1]

    full_path = os.path.join(base_dir, user_input)

    with open(full_path, 'r') as file:
        content = file.read()

    print(content)

if __name__ == '__main__':
    process_file(sys.argv[2])
